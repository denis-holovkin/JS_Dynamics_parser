import json
import logging
import math
from datetime import datetime
import aiofiles

from api_client import *
from helper_functions import create_file

log_file_name = f'log_{datetime.now().strftime("%d-%m-%Y_%H-%M")}.log'
log_file_path = create_file(log_file_name, 'logs')

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file_path, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

stats = {"errors": 0}


async def worker(name: str, queue: asyncio.Queue, session: aiohttp.ClientSession, file_lock: asyncio.Lock,
                 report_file_path):
    while True:
        declaration = await queue.get()
        try:
            logging.info(f"[{name}] Start processing declaration: {declaration['name']}")
            result = await process_declaration_excel(session, declaration, logging, stats)

            async with file_lock:
                async with aiofiles.open(report_file_path, "a", encoding="utf-8") as f:
                    await f.write(json.dumps(result, indent=4, ensure_ascii=False, default=str) + "\n")
        except Exception as e:
            logging.error(f"[{name}] Error during processing declaration {declaration['name']}: {e}")
        finally:
            queue.task_done()


async def main():
    report_file_name = f'report_{datetime.now().strftime("%d-%m-%Y_%H-%M")}.json'
    report_file_path = create_file(report_file_name, 'results')

    logging.info(f"Declarations limit: {DECLARATIONS_LIMIT}")
    logging.info(f"Concurrent limit: {CONCURRENT_LIMIT}")
    logging.info(f"Report file path: {report_file_path}")

    connector = aiohttp.TCPConnector(limit=CONCURRENT_LIMIT)

    async with aiohttp.ClientSession(connector=connector) as session:

        total_declarations_count = await get_total_declarations_count(session, logging, stats)
        logging.info(f"Total records count: {total_declarations_count}")

        if not total_declarations_count:
            logging.warning("Declarations not found")
            return

        total_pages = math.ceil(total_declarations_count / 100)
        logging.info(f"Total pages to fetch: {total_pages}")

        queue = asyncio.Queue()
        file_lock = asyncio.Lock()

        workers = []
        for i in range(CONCURRENT_LIMIT):
            task = asyncio.create_task(
                worker(f"Worker-{i + 1}", queue, session, file_lock, report_file_path)
            )
            workers.append(task)

        queue_declarations_count = 0
        for page in range(1, total_pages + 1):
            if DECLARATIONS_LIMIT and queue_declarations_count >= DECLARATIONS_LIMIT:
                break
            logging.info(f"Getting declarations for page {page}/{total_pages}...")
            try:
                declarations = await fetch_page_declarations(session, page, logging, stats)
                for declaration in declarations:
                    if declaration.get('id'):
                        await queue.put(declaration)
                        queue_declarations_count += 1

                        if DECLARATIONS_LIMIT and queue_declarations_count >= DECLARATIONS_LIMIT:
                            logging.info(
                                f"The limit {DECLARATIONS_LIMIT} declarations has been reached. Stop loading pages.")
                            break

            except Exception as e:
                logging.error(f"Error during getting {page}: {e}")

        await queue.join()

        for w in workers:
            w.cancel()

        logging.info("All declarations processed")
        logging.info(f"Total errors: {stats['errors']}")


if __name__ == "__main__":
    asyncio.run(main(), debug=True)
