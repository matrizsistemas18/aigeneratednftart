# test_aigeneratednftart.py
"""
Tests for aigeneratednftart module.
"""

import unittest
from aigeneratednftart import aigeneratednftart

class Testaigeneratednftart(unittest.TestCase):
    """Test cases for aigeneratednftart class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = aigeneratednftart()
        self.assertIsInstance(instance, aigeneratednftart)
        
    def test_run_method(self):
        """Test the run method."""
        instance = aigeneratednftart()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
