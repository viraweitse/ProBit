# test_probitexchange.py
"""
Tests for ProBitExchange module.
"""

import unittest
from probitexchange import ProBitExchange

class TestProBitExchange(unittest.TestCase):
    """Test cases for ProBitExchange class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ProBitExchange()
        self.assertIsInstance(instance, ProBitExchange)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ProBitExchange()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
