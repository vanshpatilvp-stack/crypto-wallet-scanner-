"""
Wallet address derivation from BIP-39 mnemonic phrases
"""

from typing import Dict, List
from hdwallet import HDWallet
from hdwallet.symbols import BTC, ETH, LTC
from hdwallet.derivation import BIP44Derivation
from config import CRYPTO_NETWORKS


class WalletDeriver:
    def __init__(self):
        self.networks = CRYPTO_NETWORKS
    
    def derive_wallet_addresses(self, mnemonic: str) -> Dict[str, str]:
        """
        Derive wallet addresses for all supported cryptocurrencies
        """
        addresses = {}
        
        try:
            # Bitcoin address
            btc_wallet = HDWallet(symbol=BTC)
            btc_wallet.from_mnemonic(mnemonic=mnemonic, language="english")
            btc_wallet.from_path(path=self.networks['bitcoin']['derivation_path'])
            addresses['bitcoin'] = btc_wallet.address()
            
            # Ethereum address
            eth_wallet = HDWallet(symbol=ETH)
            eth_wallet.from_mnemonic(mnemonic=mnemonic, language="english")
            eth_wallet.from_path(path=self.networks['ethereum']['derivation_path'])
            addresses['ethereum'] = eth_wallet.address()
            
            # Litecoin address
            ltc_wallet = HDWallet(symbol=LTC)
            ltc_wallet.from_mnemonic(mnemonic=mnemonic, language="english")
            ltc_wallet.from_path(path=self.networks['litecoin']['derivation_path'])
            addresses['litecoin'] = ltc_wallet.address()
            
        except Exception as e:
            print(f"Error deriving addresses: {e}")
            return {}
        
        return addresses
    
    def derive_single_address(self, mnemonic: str, crypto_type: str) -> str:
        """
        Derive address for a specific cryptocurrency
        """
        try:
            if crypto_type == 'bitcoin':
                wallet = HDWallet(symbol=BTC)
            elif crypto_type == 'ethereum':
                wallet = HDWallet(symbol=ETH)
            elif crypto_type == 'litecoin':
                wallet = HDWallet(symbol=LTC)
            else:
                return None
            
            wallet.from_mnemonic(mnemonic=mnemonic, language="english")
            wallet.from_path(path=self.networks[crypto_type]['derivation_path'])
            return wallet.address()
            
        except Exception as e:
            print(f"Error deriving {crypto_type} address: {e}")
            return None