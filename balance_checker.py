"""
Balance checker for various cryptocurrency addresses
"""

import requests
import time
from typing import Dict, Optional, Tuple
from config import CRYPTO_NETWORKS


class BalanceChecker:
    def __init__(self):
        self.networks = CRYPTO_NETWORKS
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'CryptoWalletFinder/1.0'
        })
    
    def check_bitcoin_balance(self, address: str) -> Tuple[bool, float]:
        """Check Bitcoin balance using Blockstream API"""
        try:
            url = f"{self.networks['bitcoin']['api_url']}/address/{address}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                balance_satoshis = data.get('chain_stats', {}).get('funded_txo_sum', 0)
                balance_btc = balance_satoshis / 100000000  # Convert satoshis to BTC
                return True, balance_btc
            else:
                return False, 0.0
                
        except Exception as e:
            print(f"Error checking Bitcoin balance: {e}")
            return False, 0.0
    
    def check_ethereum_balance(self, address: str) -> Tuple[bool, float]:
        """Check Ethereum balance using Etherscan API"""
        try:
            # Note: You'll need to get a free API key from etherscan.io
            api_key = "YourEtherscanAPIKey"  # Replace with actual API key
            url = f"{self.networks['ethereum']['api_url']}"
            params = {
                'module': 'account',
                'action': 'balance',
                'address': address,
                'tag': 'latest',
                'apikey': api_key
            }
            
            response = self.session.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == '1':
                    balance_wei = int(data.get('result', 0))
                    balance_eth = balance_wei / 1000000000000000000  # Convert wei to ETH
                    return True, balance_eth
                else:
                    return False, 0.0
            else:
                return False, 0.0
                
        except Exception as e:
            print(f"Error checking Ethereum balance: {e}")
            return False, 0.0
    
    def check_litecoin_balance(self, address: str) -> Tuple[bool, float]:
        """Check Litecoin balance using BlockCypher API"""
        try:
            url = f"{self.networks['litecoin']['api_url']}/addrs/{address}/balance"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                balance_satoshis = data.get('balance', 0)
                balance_ltc = balance_satoshis / 100000000  # Convert satoshis to LTC
                return True, balance_ltc
            else:
                return False, 0.0
                
        except Exception as e:
            print(f"Error checking Litecoin balance: {e}")
            return False, 0.0
    
    def check_all_balances(self, addresses: Dict[str, str]) -> Dict[str, Tuple[bool, float]]:
        """Check balances for all cryptocurrency addresses"""
        balances = {}
        
        for crypto_type, address in addresses.items():
            if crypto_type == 'bitcoin':
                balances[crypto_type] = self.check_bitcoin_balance(address)
            elif crypto_type == 'ethereum':
                balances[crypto_type] = self.check_ethereum_balance(address)
            elif crypto_type == 'litecoin':
                balances[crypto_type] = self.check_litecoin_balance(address)
            
            # Add delay to avoid rate limiting
            time.sleep(0.1)
        
        return balances
    
    def has_any_balance(self, balances: Dict[str, Tuple[bool, float]]) -> bool:
        """Check if any wallet has a balance > 0"""
        for crypto_type, (success, balance) in balances.items():
            if success and balance > 0:
                return True
        return False