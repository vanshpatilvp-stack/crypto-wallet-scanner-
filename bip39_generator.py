"""
BIP-39 mnemonic phrase generator
"""

import random
from typing import List
from mnemonic import Mnemonic
from config import BIP39_CONFIG


class BIP39Generator:
    def __init__(self, language: str = 'english'):
        self.mnemo = Mnemonic(language)
        self.word_count = BIP39_CONFIG['word_count']
    
    def generate_random_mnemonic(self) -> str:
        """Generate a random 12-word mnemonic phrase"""
        # Generate random entropy (128 bits for 12 words)
        entropy = random.getrandbits(128)
        entropy_bytes = entropy.to_bytes(16, byteorder='big')
        
        # Generate mnemonic from entropy
        mnemonic = self.mnemo.to_mnemonic(entropy_bytes)
        return mnemonic
    
    def generate_mnemonic_from_entropy(self, entropy: bytes) -> str:
        """Generate mnemonic from specific entropy"""
        return self.mnemo.to_mnemonic(entropy)
    
    def validate_mnemonic(self, mnemonic: str) -> bool:
        """Validate if a mnemonic phrase is valid"""
        return self.mnemo.check(mnemonic)
    
    def get_wordlist(self) -> List[str]:
        """Get the BIP-39 wordlist"""
        return self.mnemo.wordlist
    
    def generate_custom_mnemonic(self, word_indices: List[int]) -> str:
        """Generate mnemonic from specific word indices"""
        wordlist = self.get_wordlist()
        words = [wordlist[i] for i in word_indices]
        return ' '.join(words)