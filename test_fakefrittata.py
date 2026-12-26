# test_fakefrittata.py
"""
Tests for FakeFrittata module.
"""

import unittest
from fakefrittata import FakeFrittata

class TestFakeFrittata(unittest.TestCase):
    """Test cases for FakeFrittata class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = FakeFrittata()
        self.assertIsInstance(instance, FakeFrittata)
        
    def test_run_method(self):
        """Test the run method."""
        instance = FakeFrittata()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
