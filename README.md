# Stock Ticker Fetcher

This script fetches a list of stock tickers from the Polygon.io API and prints them to the console.

## Features

- Fetches a list of actively traded stock tickers.
- Paginates through the API results to get all available tickers.
- Uses an API key from a `.env` file for authentication.

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/your-repository.git
   ```
2. **Navigate to the project directory:**
   ```bash
   cd stock-trading-python-app
   ```
3. **Create a virtual environment:**
   ```bash
   python3 -m venv pythonenv
   ```
4. **Activate the virtual environment:**
   ```bash
   source pythonenv/bin/activate
   ```
5. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
6. **Create a `.env` file:**
   ```
   POLYGON_API_KEY=your_polygon_api_key
   ```
   Replace `your_polygon_api_key` with your actual Polygon.io API key.

## Usage

To run the script, execute the following command:

```bash
python script.py
```

The script will print a list of stock tickers to the console.

## Dependencies

- `requests`
- `python-dotenv`

You can find these dependencies in the `requirements.txt` file.
