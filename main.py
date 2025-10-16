#!/usr/bin/env python3
"""
Crypto Wallet Brute Force Finder
A tool to generate random BIP-39 mnemonic phrases and check if the corresponding wallets have balances
"""

import sys
import argparse
from colorama import Fore, Style, init

from brute_force_engine import BruteForceEngine
from config import BRUTE_FORCE_CONFIG

# Initialize colorama
init(autoreset=True)


def print_banner():
    """Print the application banner"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║           🔐 CRYPTO WALLET BRUTE FORCE FINDER 🔐            ║
║                                                              ║
║  Generate random BIP-39 mnemonic phrases and check if       ║
║  the corresponding wallets have balances on the blockchain  ║
║                                                              ║
║  Supported Cryptocurrencies:                                ║
║  • Bitcoin (BTC) - Native SegWit addresses                  ║
║  • Ethereum (ETH) - Standard addresses                      ║
║  • Litecoin (LTC) - Native SegWit addresses                ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(banner)


def print_warning():
    """Print legal and ethical warning"""
    warning = f"""
{Fore.RED}⚠️  IMPORTANT LEGAL AND ETHICAL NOTICE ⚠️

This tool is for EDUCATIONAL and RESEARCH purposes only!

LEGAL WARNINGS:
• Only use this tool on wallets you own or have explicit permission to test
• Brute forcing wallets you don't own may be illegal in your jurisdiction
• The probability of finding a wallet with balance is astronomically low
• This tool is not designed for malicious purposes

ETHICAL CONSIDERATIONS:
• Respect others' privacy and property
• Use responsibly and within legal boundaries
• Consider the environmental impact of excessive API calls
• This is primarily a learning exercise about cryptography and blockchain

By using this tool, you agree to use it responsibly and legally.
{Style.RESET_ALL}
"""
    print(warning)


def get_user_confirmation():
    """Get user confirmation before starting"""
    while True:
        response = input(f"{Fore.YELLOW}Do you understand and agree to use this tool responsibly? (yes/no): ").lower().strip()
        if response in ['yes', 'y']:
            return True
        elif response in ['no', 'n']:
            return False
        else:
            print(f"{Fore.RED}Please enter 'yes' or 'no'")


def parse_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="Crypto Wallet Brute Force Finder",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Run with default settings
  python main.py --threads 20      # Use 20 threads
  python main.py --max-attempts 1000000  # Limit to 1 million attempts
  python main.py --no-save         # Don't save found wallets to file
        """
    )
    
    parser.add_argument(
        '--threads', '-t',
        type=int,
        default=BRUTE_FORCE_CONFIG['max_threads'],
        help=f"Number of threads to use (default: {BRUTE_FORCE_CONFIG['max_threads']})"
    )
    
    parser.add_argument(
        '--max-attempts', '-m',
        type=int,
        default=BRUTE_FORCE_CONFIG['max_attempts'],
        help=f"Maximum number of attempts (default: {BRUTE_FORCE_CONFIG['max_attempts']:,})"
    )
    
    parser.add_argument(
        '--delay', '-d',
        type=float,
        default=BRUTE_FORCE_CONFIG['delay_between_checks'],
        help=f"Delay between checks in seconds (default: {BRUTE_FORCE_CONFIG['delay_between_checks']})"
    )
    
    parser.add_argument(
        '--no-save',
        action='store_true',
        help="Don't save found wallets to file"
    )
    
    parser.add_argument(
        '--output-file', '-o',
        type=str,
        default=BRUTE_FORCE_CONFIG['output_file'],
        help=f"Output file for found wallets (default: {BRUTE_FORCE_CONFIG['output_file']})"
    )
    
    parser.add_argument(
        '--skip-warning',
        action='store_true',
        help="Skip the legal warning (not recommended)"
    )
    
    return parser.parse_args()


def main():
    """Main function"""
    try:
        # Print banner
        print_banner()
        
        # Parse arguments
        args = parse_arguments()
        
        # Update configuration based on arguments
        BRUTE_FORCE_CONFIG['max_threads'] = args.threads
        BRUTE_FORCE_CONFIG['max_attempts'] = args.max_attempts
        BRUTE_FORCE_CONFIG['delay_between_checks'] = args.delay
        BRUTE_FORCE_CONFIG['save_found_wallets'] = not args.no_save
        BRUTE_FORCE_CONFIG['output_file'] = args.output_file
        
        # Show warning unless skipped
        if not args.skip_warning:
            print_warning()
            if not get_user_confirmation():
                print(f"{Fore.GREEN}Exiting. Thank you for being responsible!")
                sys.exit(0)
        
        # Create and start brute force engine
        engine = BruteForceEngine()
        engine.start_brute_force()
        
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Interrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()