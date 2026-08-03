from config import *
import aiohttp
import asyncio

from helper_functions import get_dynamic_useragent
from excel_parser import parse_excel_content


async def get_total_declarations_count(session: aiohttp.ClientSession, logging, stats, retries=3) -> int:
    url = "https://apiopenapk.rks-gov.net/api/v1/opendata/declarations?pageNumber=1&pageSize=100"
    headers = {
        'User-Agent': get_dynamic_useragent(),
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'x-api-key': X_API_KEY,
        'Accept': 'application/json'
    }

    async with session.get(url, headers=headers) as response:
        for attempt in range(retries):
            try:
                response.raise_for_status()
                data = await response.json()
                return data.get('totalCount', 0)
            except Exception as e:
                if attempt == retries - 1:
                    logging.error(
                        f'Error after {retries} attempts to make request for total declarations count {url}. {e}')
                    raise e
                stats['errors'] += 1
                await asyncio.sleep(1 * (attempt + 1))
    return 0


async def fetch_page_declarations(session: aiohttp.ClientSession, page_number: int, logging, stats, retries=3) -> list:
    url = f"https://apiopenapk.rks-gov.net/api/v1/opendata/declarations?pageNumber={page_number}&pageSize=100"
    headers = {
        'User-Agent': get_dynamic_useragent(),
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'x-api-key': X_API_KEY,
        'Accept': 'application/json'
    }

    async with session.get(url, headers=headers) as response:
        for attempt in range(retries):
            try:
                response.raise_for_status()
                data = await response.json()
                return data.get('items', [])
            except Exception as e:
                if attempt == retries - 1:
                    logging.error(
                        f'Error after {retries} attempts to make request to get page declarations {url}. {e}')
                    raise e
                stats['errors'] += 1
                await asyncio.sleep(1 * (attempt + 1))
    return []


async def process_declaration_excel(session: aiohttp.ClientSession, declaration: dict, logging, stats,
                                    retries=3) -> dict:
    declaration_id = declaration['id']
    url = f"https://apiopenapk.rks-gov.net/api/v1/declarations/{declaration_id}/excel"
    headers = {
        'User-Agent': get_dynamic_useragent(),
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'x-api-key': X_API_KEY,
        'Accept': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet, application/octet-stream, */*'
    }

    async with session.get(url, headers=headers) as response:
        for attempt in range(retries):
            try:
                response.raise_for_status()
                content = await response.read()
                break
            except Exception as e:
                if attempt == retries - 1:
                    logging.error(f'Failed to download declaration file {declaration_id}: {e}')
                    raise e
                stats['errors'] += 1
                await asyncio.sleep(1 * (attempt + 1))
    result = await asyncio.to_thread(parse_excel_content, content, declaration)
    return result
