# RKS Open Data Declaration Scraper

## Project Structure

```text
.
├── config.py             # Global configurations, API keys, and execution limits
├── api_client.py         # Asynchronous HTTP requests and API endpoints communication
├── excel_parser.py       # Excel spreadsheet parsing & dynamic data mapping logic
├── helper_functions.py   # User-Agent rotation and output data templates
├── main.py               # Orchestrator, asyncio queue workers, and logger initialization
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

##  Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/denis-holovkin/JS_Dynamics_parser.git
cd JS_Dynamics_parser
```

### 2. Set Up a Virtual Environment

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**

```bat
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## ️ Configuration

Edit `config.py`:

```python
# Your API Key for the RKS Open Data platform
X_API_KEY = "your_api_key_here"

# Maximum number of concurrent workers (HTTP requests & Excel parsing)
CONCURRENT_LIMIT = 25 

# Maximum number of declarations to process (set to None or 0 to fetch ALL)
DECLARATIONS_LIMIT = 100 
```

>  **Tip:** Adjust `CONCURRENT_LIMIT` based on your CPU and network. For testing, set `DECLARATIONS_LIMIT = 15`.

##  Running the Scraper

```bash
python main.py
```

## 📂 Output Directories

- **logs/** – Detailed log files (`log_DD-MM-YYYY_HH-MM.log`)
- **results/** – Final JSON reports (`report_DD-MM-YYYY_HH-MM.json`)
