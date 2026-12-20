# test_chertnode.py
"""
Tests for chertnode module.
"""

import unittest
from chertnode import chertnode

class Testchertnode(unittest.TestCase):
    """Test cases for chertnode class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = chertnode()
        self.assertIsInstance(instance, chertnode)
        
    def test_run_method(self):
        """Test the run method."""
        instance = chertnode()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
