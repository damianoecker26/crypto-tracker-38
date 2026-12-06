# crypto-tracker-38

Crypto-tracker-38 is a lightweight Python command-line utility designed to monitor real-time cryptocurrency price fluctuations. It provides developers and traders with a clean, low-latency interface to track their favorite assets directly from the terminal.

## Features

*   **Live Price Streaming:** Fetches real-time price data using the CoinGecko API with sub-second latency.
*   **Custom Portfolio Alerts:** Configurable threshold notifications that trigger desktop alerts when a coin hits a specific target price.
*   **Historical Data Export:** Generates clean CSV reports for your tracked assets, making it easy to import data into Excel or Pandas for analysis.
*   **Minimalist UI:** Utilizes `rich` to provide a visually aesthetic and responsive table layout within your CLI.

## Installation

Ensure you have Python 3.9+ installed. Clone the repository and install the dependencies:

```bash
git clone https://github.com/Developer/crypto-tracker-38.git
cd crypto-tracker-38
pip install -r requirements.txt
```

## Usage

To start tracking the top 10 cryptocurrencies, run the following command:

```bash
python main.py --limit 10
```

To set a specific alert for Bitcoin (BTC) reaching $70,000:

```bash
python main.py --symbol btc --alert 70000
```

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.