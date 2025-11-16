"""
Comprehensive test suite for FDE Package Sorting System
Tests all edge cases and classification rules.
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test cases for the package sorting function."""
    
    def test_standard_packages(self):
        """Test standard packages (not bulky, not heavy)."""
        # Small package, light weight
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        
        # Medium package, still standard
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
        
        # Just under all thresholds
        self.assertEqual(sort(149, 50, 50, 19.9), "STANDARD")
        
        # Volume just under threshold
        self.assertEqual(sort(99, 99, 99, 15), "STANDARD")
    
    def test_bulky_by_volume(self):
        """Test packages that are bulky due to volume >= 1,000,000 cm³."""
        # Exactly at volume threshold, not heavy
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Well over volume threshold
        self.assertEqual(sort(200, 100, 100, 15), "SPECIAL")
        
        # Large volume with small dimensions
        self.assertEqual(sort(120, 120, 70, 5), "SPECIAL")
    
    def test_bulky_by_dimension(self):
        """Test packages that are bulky due to any dimension >= 150 cm."""
        # Width at threshold
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")
        
        # Height at threshold
        self.assertEqual(sort(50, 150, 50, 15), "SPECIAL")
        
        # Length at threshold
        self.assertEqual(sort(50, 50, 150, 5), "SPECIAL")
        
        # Multiple dimensions over threshold
        self.assertEqual(sort(150, 150, 50, 10), "SPECIAL")
        
        # All dimensions over threshold
        self.assertEqual(sort(200, 200, 200, 15), "SPECIAL")
    
    def test_heavy_packages(self):
        """Test packages that are heavy (>= 20 kg) but not bulky."""
        # Exactly at weight threshold
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")
        
        # Well over weight threshold
        self.assertEqual(sort(30, 30, 30, 50), "SPECIAL")
        
        # Small package but heavy
        self.assertEqual(sort(10, 10, 10, 25), "SPECIAL")
    
    def test_rejected_packages(self):
        """Test packages that are both bulky AND heavy (rejected)."""
        # Bulky by volume and heavy
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # Bulky by dimension and heavy
        self.assertEqual(sort(150, 50, 50, 20), "REJECTED")
        
        # Well over both thresholds
        self.assertEqual(sort(200, 200, 200, 50), "REJECTED")
        
        # Multiple dimensions over, heavy weight
        self.assertEqual(sort(150, 150, 100, 30), "REJECTED")
        
        # Exactly at both thresholds
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Just under volume threshold (99^3 = 970,299)
        self.assertEqual(sort(99, 99, 99, 19), "STANDARD")
        
        # Just at volume threshold (100^3 = 1,000,000)
        self.assertEqual(sort(100, 100, 100, 19), "SPECIAL")
        
        # Just under dimension threshold (but volume is large: 149^3 = 3,307,949)
        self.assertEqual(sort(149, 149, 149, 19), "SPECIAL")
        
        # Just at dimension threshold
        self.assertEqual(sort(150, 10, 10, 19), "SPECIAL")
        
        # Just under weight threshold
        self.assertEqual(sort(50, 50, 50, 19.99), "STANDARD")
        
        # Just at weight threshold
        self.assertEqual(sort(50, 50, 50, 20.0), "SPECIAL")
        
        # Minimum values
        self.assertEqual(sort(1, 1, 1, 0.1), "STANDARD")
        
        # Zero dimensions (edge case)
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")
    
    def test_various_combinations(self):
        """Test various realistic package combinations."""
        # Tall but thin package (not bulky)
        self.assertEqual(sort(10, 140, 10, 5), "STANDARD")
        
        # Long but thin package (bulky by dimension)
        self.assertEqual(sort(5, 5, 151, 10), "SPECIAL")
        
        # Flat but large area (bulky by volume if third dimension is large enough)
        self.assertEqual(sort(200, 200, 30, 15), "SPECIAL")
        
        # Dense small package (heavy but not bulky)
        self.assertEqual(sort(20, 20, 20, 25), "SPECIAL")


def run_tests():
    """Run all tests and display results."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestPackageSorter)
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Total Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
