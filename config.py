"""
Configuration file for the crypto wallet brute force finder
"""

# Supported cryptocurrency networks
CRYPTO_NETWORKS = {
    'bitcoin': {
        'name': 'Bitcoin',
        'symbol': 'BTC',
        'api_url': 'https://blockstream.info/api',
        'explorer_url': 'https://blockstream.info/address/',
        'derivation_path': "m/84'/0'/0'/0/0"  # Native SegWit (P2WPKH)
    },
    'ethereum': {
        'name': 'Ethereum',
        'symbol': 'ETH',
        'api_url': 'https://api.etherscan.io/api',
        'explorer_url': 'https://etherscan.io/address/',
        'derivation_path': "m/44'/60'/0'/0/0"
    },
    'litecoin': {
        'name': 'Litecoin',
        'symbol': 'LTC',
        'api_url': 'https://api.blockcypher.com/v1/ltc/main',
        'explorer_url': 'https://blockchair.com/litecoin/address/',
        'derivation_path': "m/84'/2'/0'/0/0"
    }
}

# Brute force settings
BRUTE_FORCE_CONFIG = {
    'max_threads': 10,
    'batch_size': 100,
    'delay_between_checks': 0.1,  # seconds
    'max_attempts': 1000000,  # Maximum number of attempts
    'save_found_wallets': True,
    'output_file': 'found_wallets.txt'
}

# BIP-39 wordlist settings
BIP39_CONFIG = {
    'word_count': 12,
    'wordlist_language': 'english'
}