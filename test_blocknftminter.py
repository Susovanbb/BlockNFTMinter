# test_blocknftminter.py
"""
Tests for BlockNFTMinter module.
"""

import unittest
from blocknftminter import BlockNFTMinter

class TestBlockNFTMinter(unittest.TestCase):
    """Test cases for BlockNFTMinter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTMinter()
        self.assertIsInstance(instance, BlockNFTMinter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTMinter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
