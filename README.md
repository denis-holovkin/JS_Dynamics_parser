======================================================================
🚀 RKS Open Data Declaration Scraper
======================================================================

A high-performance, asynchronous Python scraper designed to download, 
extract, and parse financial declaration records from the RKS Government 
Open Data API.

Built with an Event-Loop friendly architecture, it handles non-blocking 
network requests, offloads heavy Excel processing to separate threads, 
and saves structured JSON reports efficiently.


----------------------------------------------------------------------
📁 Project Structure
----------------------------------------------------------------------
.
├── config.py             # Global configurations, API keys, and execution limits
├── api_client.py         # Asynchronous HTTP requests and API endpoints communication
├── excel_parser.py       # Excel spreadsheet parsing & dynamic data mapping logic
├── helper_functions.py   # User-Agent rotation and output data templates
├── main.py               # Orchestrator, asyncio queue workers, and logger initialization
├── requirements.txt      # Project dependencies
└── README.txt            # Project documentation


----------------------------------------------------------------------
⚙️ Installation & Setup
----------------------------------------------------------------------

1. Clone the Repository
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name

2. Set Up a Virtual Environment (Recommended)
   # On macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate

   # On Windows
   python -m venv .venv
   .venv\Scripts\activate

3. Install Dependencies
   Install all required libraries specified in the `requirements.txt` file:
   pip install -r requirements.txt


----------------------------------------------------------------------
🎛️ Configuration
----------------------------------------------------------------------
All runtime behavior can be tweaked inside the `config.py` file without 
modifying the core codebase:

# config.py

# Your API Key for the RKS Open Data platform
X_API_KEY = "your_api_key_here"

# Maximum number of concurrent workers (HTTP requests & Excel parsing)
CONCURRENT_LIMIT = 5 

# Maximum number of declarations to process (set to None or 0 to fetch ALL)
DECLARATIONS_LIMIT = 100 

💡 Tip: Adjust CONCURRENT_LIMIT depending on your network bandwidth and 
system CPU cores. For testing runs, set DECLARATIONS_LIMIT = 10 to verify 
output before running a full scrape.


----------------------------------------------------------------------
🚀 Running the Scraper
----------------------------------------------------------------------
Once your configuration and dependencies are set up, run the orchestrator:

python main.py

Output Directories:
* logs/: Detailed log files (log_DD-MM-YYYY_HH-MM.log) tracking system 
  events and retry errors.
* results/: Final JSON outputs (report_DD-MM-YYYY_HH-MM.json) containing 
  all parsed declaration records.


----------------------------------------------------------------------
🛡️ Exception & Error Handling
----------------------------------------------------------------------
The scraper is equipped with built-in resilience:
* Retry Mechanism: Automatically retries failed API calls with exponential 
  backoff before throwing an error.
* Global Error Counter: Logs and prints total failed attempts at the end 
  of execution for easy monitoring.


----------------------------------------------------------------------
📄 License
----------------------------------------------------------------------
Distributed under the MIT License.
EOF