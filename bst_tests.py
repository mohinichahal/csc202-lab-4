import sys
import unittest
from typing import *
from dataclasses import dataclass
sys.setrecursionlimit(10**6)

from bst import *

@dataclass(frozen=True)
class Point2:
    x: float
    y: float

def comes_before( a: Any, b:Any) -> bool:
    return a < b 



class BSTTests(unittest.TestCase):

    # Test BST with integers
    def test_integer_bst(self):
        bst = BinarySearchTree(lambda a, b: a < b)
        for v in [5, 3, 7, 1, 4, 6, 8]:
            bst = insert(bst, v)
        self.assertTrue(lookup(bst, 4))
        self.assertFalse(lookup(bst, 10))
        bst = delete(bst, 3)
        self.assertFalse(lookup(bst, 3))
        self.assertTrue(lookup(bst, 5))

    # Test BST with strings (alphabetical order)
    def test_string_bst(self):
        bst = BinarySearchTree(lambda a, b: a < b)
        for v in ["apple", "banana", "cherry"]:
            bst = insert(bst, v)
        self.assertTrue(lookup(bst, "banana"))
        bst = delete(bst, "banana")
        self.assertFalse(lookup(bst, "banana"))
        self.assertTrue(lookup(bst, "apple"))

    # Test BST with Point2 (distance from origin)
    def test_point2_bst(self):
        bst = BinarySearchTree(lambda a, b: (a.x**2 + a.y**2) < (b.x**2 + b.y**2))
        points = [Point2(1,1), Point2(2,2), Point2(0,3)]
        for p in points:
            bst = insert(bst, p)
        self.assertTrue(lookup(bst, Point2(1,1)))
        bst = delete(bst, Point2(2,2))
        self.assertFalse(lookup(bst, Point2(2,2)))
        self.assertTrue(lookup(bst, Point2(0,3)))

if __name__ == "__main__":
    unittest.main()
