"""
Brute force engine for finding crypto wallets with balances
"""

import threading
import time
import json
from datetime import datetime
from typing import Dict, List, Optional
from queue import Queue
from tqdm import tqdm
from colorama import Fore, Style, init

from bip39_generator import BIP39Generator
from wallet_deriver import WalletDeriver
from balance_checker import BalanceChecker
from config import BRUTE_FORCE_CONFIG, CRYPTO_NETWORKS

# Initialize colorama for colored output
init(autoreset=True)


class BruteForceEngine:
    def __init__(self):
        self.bip39_gen = BIP39Generator()
        self.wallet_deriver = WalletDeriver()
        self.balance_checker = BalanceChecker()
        
        self.config = BRUTE_FORCE_CONFIG
        self.found_wallets = []
        self.attempts = 0
        self.start_time = None
        self.running = False
        
        # Threading
        self.threads = []
        self.results_queue = Queue()
        self.stop_event = threading.Event()
        
        # Statistics
        self.stats = {
            'total_attempts': 0,
            'wallets_found': 0,
            'bitcoin_found': 0,
            'ethereum_found': 0,
            'litecoin_found': 0,
            'start_time': None,
            'last_found_time': None
        }
    
    def worker_thread(self, thread_id: int):
        """Worker thread for brute forcing wallets"""
        while not self.stop_event.is_set():
            try:
                # Generate random mnemonic
                mnemonic = self.bip39_gen.generate_random_mnemonic()
                
                # Derive wallet addresses
                addresses = self.wallet_deriver.derive_wallet_addresses(mnemonic)
                
                if not addresses:
                    continue
                
                # Check balances
                balances = self.balance_checker.check_all_balances(addresses)
                
                # Check if any wallet has balance
                if self.balance_checker.has_any_balance(balances):
                    wallet_info = {
                        'mnemonic': mnemonic,
                        'addresses': addresses,
                        'balances': balances,
                        'found_time': datetime.now().isoformat(),
                        'thread_id': thread_id
                    }
                    
                    self.results_queue.put(('found', wallet_info))
                
                # Update statistics
                self.results_queue.put(('attempt', thread_id))
                
                # Small delay to prevent overwhelming APIs
                time.sleep(self.config['delay_between_checks'])
                
            except Exception as e:
                print(f"{Fore.RED}Error in thread {thread_id}: {e}")
                continue
    
    def process_results(self):
        """Process results from worker threads"""
        while self.running:
            try:
                result_type, data = self.results_queue.get(timeout=1)
                
                if result_type == 'found':
                    self.found_wallets.append(data)
                    self.stats['wallets_found'] += 1
                    self.stats['last_found_time'] = datetime.now().isoformat()
                    
                    # Count by cryptocurrency
                    for crypto_type, (success, balance) in data['balances'].items():
                        if success and balance > 0:
                            self.stats[f'{crypto_type}_found'] += 1
                    
                    self.display_found_wallet(data)
                    
                    # Save to file if configured
                    if self.config['save_found_wallets']:
                        self.save_found_wallet(data)
                
                elif result_type == 'attempt':
                    self.stats['total_attempts'] += 1
                    self.attempts += 1
                
            except:
                continue
    
    def display_found_wallet(self, wallet_info: Dict):
        """Display information about a found wallet"""
        print(f"\n{Fore.GREEN}{'='*60}")
        print(f"{Fore.GREEN}🎉 WALLET FOUND! 🎉")
        print(f"{Fore.GREEN}{'='*60}")
        print(f"{Fore.YELLOW}Mnemonic: {wallet_info['mnemonic']}")
        print(f"{Fore.YELLOW}Found at: {wallet_info['found_time']}")
        print(f"{Fore.YELLOW}Thread ID: {wallet_info['thread_id']}")
        print(f"\n{Fore.CYAN}Addresses and Balances:")
        
        for crypto_type, address in wallet_info['addresses'].items():
            success, balance = wallet_info['balances'][crypto_type]
            symbol = CRYPTO_NETWORKS[crypto_type]['symbol']
            
            if success and balance > 0:
                print(f"{Fore.GREEN}  {crypto_type.upper()}: {address}")
                print(f"{Fore.GREEN}  Balance: {balance:.8f} {symbol}")
                print(f"{Fore.BLUE}  Explorer: {CRYPTO_NETWORKS[crypto_type]['explorer_url']}{address}")
            else:
                print(f"{Fore.RED}  {crypto_type.upper()}: {address} (No balance)")
            
            print()
        
        print(f"{Fore.GREEN}{'='*60}\n")
    
    def save_found_wallet(self, wallet_info: Dict):
        """Save found wallet to file"""
        try:
            with open(self.config['output_file'], 'a') as f:
                f.write(json.dumps(wallet_info, indent=2) + '\n\n')
        except Exception as e:
            print(f"{Fore.RED}Error saving wallet: {e}")
    
    def display_stats(self):
        """Display current statistics"""
        if self.stats['start_time']:
            elapsed = time.time() - self.stats['start_time']
            rate = self.stats['total_attempts'] / elapsed if elapsed > 0 else 0
            
            print(f"\r{Fore.CYAN}Attempts: {self.stats['total_attempts']:,} | "
                  f"Found: {self.stats['wallets_found']} | "
                  f"Rate: {rate:.1f}/s | "
                  f"Elapsed: {elapsed:.0f}s", end="")
    
    def start_brute_force(self):
        """Start the brute force process"""
        print(f"{Fore.CYAN}Starting crypto wallet brute force finder...")
        print(f"{Fore.CYAN}Threads: {self.config['max_threads']}")
        print(f"{Fore.CYAN}Max attempts: {self.config['max_attempts']:,}")
        print(f"{Fore.CYAN}Checking: Bitcoin, Ethereum, Litecoin")
        print(f"{Fore.YELLOW}Press Ctrl+C to stop\n")
        
        self.running = True
        self.start_time = time.time()
        self.stats['start_time'] = self.start_time
        
        # Start worker threads
        for i in range(self.config['max_threads']):
            thread = threading.Thread(target=self.worker_thread, args=(i,))
            thread.daemon = True
            thread.start()
            self.threads.append(thread)
        
        # Start result processing thread
        result_thread = threading.Thread(target=self.process_results)
        result_thread.daemon = True
        result_thread.start()
        
        try:
            # Main loop with progress display
            with tqdm(total=self.config['max_attempts'], desc="Brute Forcing", unit="attempts") as pbar:
                while self.running and self.attempts < self.config['max_attempts']:
                    time.sleep(1)
                    pbar.update(self.stats['total_attempts'] - pbar.n)
                    pbar.set_postfix({
                        'Found': self.stats['wallets_found'],
                        'BTC': self.stats['bitcoin_found'],
                        'ETH': self.stats['ethereum_found'],
                        'LTC': self.stats['litecoin_found']
                    })
                    
                    if self.stats['total_attempts'] >= self.config['max_attempts']:
                        break
                        
        except KeyboardInterrupt:
            print(f"\n{Fore.YELLOW}Stopping brute force...")
        
        finally:
            self.stop()
    
    def stop(self):
        """Stop the brute force process"""
        self.running = False
        self.stop_event.set()
        
        # Wait for threads to finish
        for thread in self.threads:
            thread.join(timeout=1)
        
        # Display final statistics
        self.display_final_stats()
    
    def display_final_stats(self):
        """Display final statistics"""
        elapsed = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
        rate = self.stats['total_attempts'] / elapsed if elapsed > 0 else 0
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}FINAL STATISTICS")
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}Total attempts: {self.stats['total_attempts']:,}")
        print(f"{Fore.YELLOW}Wallets found: {self.stats['wallets_found']}")
        print(f"{Fore.YELLOW}Bitcoin found: {self.stats['bitcoin_found']}")
        print(f"{Fore.YELLOW}Ethereum found: {self.stats['ethereum_found']}")
        print(f"{Fore.YELLOW}Litecoin found: {self.stats['litecoin_found']}")
        print(f"{Fore.YELLOW}Elapsed time: {elapsed:.1f} seconds")
        print(f"{Fore.YELLOW}Rate: {rate:.1f} attempts/second")
        print(f"{Fore.CYAN}{'='*60}")
        
        if self.found_wallets:
            print(f"\n{Fore.GREEN}Found wallets saved to: {self.config['output_file']}")
        else:
            print(f"\n{Fore.RED}No wallets with balances found.")