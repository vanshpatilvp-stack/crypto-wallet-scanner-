# Crypto Wallet Brute Force Finder

A Python tool that generates random BIP-39 mnemonic phrases and checks if the corresponding cryptocurrency wallets have balances on the blockchain.

## ⚠️ Legal and Ethical Notice

**This tool is for EDUCATIONAL and RESEARCH purposes only!**

- Only use this tool on wallets you own or have explicit permission to test
- Brute forcing wallets you don't own may be illegal in your jurisdiction
- The probability of finding a wallet with balance is astronomically low
- This tool is not designed for malicious purposes

## Features

- **BIP-39 Mnemonic Generation**: Generates random 12-word mnemonic phrases using the BIP-39 standard
- **Multi-Currency Support**: Checks balances for Bitcoin, Ethereum, and Litecoin
- **Address Derivation**: Derives wallet addresses using proper derivation paths
- **Real-time Balance Checking**: Uses public APIs to check actual balances
- **Multi-threading**: Parallel processing for faster brute forcing
- **Progress Tracking**: Real-time statistics and progress display
- **Wallet Saving**: Saves found wallets with balances to a file
- **Colored Output**: Easy-to-read terminal output with colors

## Supported Cryptocurrencies

- **Bitcoin (BTC)**: Native SegWit (P2WPKH) addresses
- **Ethereum (ETH)**: Standard addresses
- **Litecoin (LTC)**: Native SegWit addresses

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python main.py
```

### Advanced Usage

```bash
# Use 20 threads with 1 million max attempts
python main.py --threads 20 --max-attempts 1000000

# Don't save found wallets to file
python main.py --no-save

# Custom output file
python main.py --output-file my_found_wallets.txt

# Skip legal warning (not recommended)
python main.py --skip-warning
```

### Command Line Options

- `--threads, -t`: Number of threads to use (default: 10)
- `--max-attempts, -m`: Maximum number of attempts (default: 1,000,000)
- `--delay, -d`: Delay between checks in seconds (default: 0.1)
- `--no-save`: Don't save found wallets to file
- `--output-file, -o`: Output file for found wallets (default: found_wallets.txt)
- `--skip-warning`: Skip the legal warning (not recommended)

## Configuration

You can modify the configuration in `config.py`:

- Add new cryptocurrency networks
- Adjust brute force settings
- Modify BIP-39 parameters

## API Keys

For Ethereum balance checking, you'll need a free API key from [Etherscan](https://etherscan.io/apis):

1. Sign up for a free account at etherscan.io
2. Get your API key from the API section
3. Replace `"YourEtherscanAPIKey"` in `balance_checker.py` with your actual API key

## How It Works

1. **Mnemonic Generation**: Generates random 128-bit entropy and converts it to a 12-word BIP-39 mnemonic
2. **Address Derivation**: Derives wallet addresses for each supported cryptocurrency using proper HD wallet derivation paths
3. **Balance Checking**: Queries public APIs to check if the addresses have any balance
4. **Result Processing**: Displays found wallets and saves them to a file

## Technical Details

- Uses the `bip-utils` library for BIP-39 mnemonic generation
- Uses the `hdwallet` library for address derivation
- Implements proper derivation paths for each cryptocurrency
- Uses public APIs for balance checking (no private keys required)
- Multi-threaded for parallel processing

## Output

When a wallet with balance is found, the tool displays:

- The mnemonic phrase
- All derived addresses
- Balances for each cryptocurrency
- Blockchain explorer links
- Timestamp of discovery

Found wallets are also saved to a JSON file for later analysis.

## Probability

The probability of finding a wallet with balance is extremely low:

- There are 2^128 possible 12-word BIP-39 mnemonics
- The number of wallets with actual balances is minuscule compared to the total address space
- This tool is primarily for educational purposes and understanding blockchain technology

## Disclaimer

This tool is provided for educational and research purposes only. The authors are not responsible for any misuse of this tool. Users must comply with all applicable laws and regulations in their jurisdiction.

## License

This project is for educational purposes. Use responsibly and legally.