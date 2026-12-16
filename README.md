# crypto-tracker-38

Crypto-tracker-38 is a high-performance Python utility designed to monitor real-time cryptocurrency price fluctuations and portfolio valuation. It provides traders with automated alerts and historical trend analysis directly through the command line.

## Features

*   **Real-time Market Data:** Fetches live price updates for over 100+ crypto assets using the CoinGecko API.
*   **Portfolio Tracking:** Calculates total holdings value based on user-defined quantity inputs and current market rates.
*   **Custom Alert System:** Configurable price thresholds that trigger desktop notifications or console logs when a target price is reached.
*   **Data Visualization:** Generates simple CLI-based ASCII charts to visualize 24-hour price trends for selected assets.

## Installation

Ensure you have Python 3.9+ installed. Clone the repository and install the dependencies:

```bash
git clone https://github.com/Developer/crypto-tracker-38.git
cd crypto-tracker-38
pip install -r requirements.txt
```

## Usage

To monitor a specific asset, such as Bitcoin, run the tracker with the symbol flag:

```bash
python main.py --symbol btc --alert 50000
```

To view your current portfolio summary, execute the script with your configuration file:

```bash
python main.py --portfolio my_holdings.json
```

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.