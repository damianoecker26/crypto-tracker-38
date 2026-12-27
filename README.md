# crypto-tracker-38

Crypto-tracker-38 is a lightweight Python command-line utility designed for real-time monitoring of cryptocurrency market data. It provides high-frequency price tracking and customizable alerts to help traders stay updated on portfolio performance.

## Features

*   **Real-time Price Engine:** Fetches live price data from multiple global exchanges using asynchronous requests for minimal latency.
*   **Threshold Alerts:** Set custom trigger prices for specific assets and receive desktop notifications when targets are hit.
*   **Portfolio Tracking:** Automatically calculate total holdings value based on your local CSV wallet configuration.
*   **Visual Data Tables:** Uses `Rich` to render beautiful, color-coded terminal dashboards for instant market analysis.

## Installation

Ensure you have Python 3.9+ installed. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/crypto-tracker-38.git
cd crypto-tracker-38
pip install -r requirements.txt
```

## Usage

To start tracking your favorite coins, run the tracker directly from your terminal by specifying the symbols:

```bash
python main.py --symbols BTC,ETH,SOL --interval 30
```

To monitor your specific portfolio holdings, create a `holdings.csv` file and run:

```bash
python main.py --portfolio holdings.csv
```

## Configuration

You can customize your API endpoints and notification settings by modifying the `config.yaml` file located in the root directory.

---

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)