import sys
import unittest
from typing import *
from dataclasses import dataclass
sys.setrecursionlimit(10**6) 

# Use your starting structure
BinTree: TypeAlias = Optional['BTNode']

@dataclass(frozen=True)
class BTNode: 
    left: BinTree
    right: BinTree
    value: Any

@dataclass(frozen=True)
class BinarySearchTree:
    comes_before: Callable[[Any, Any], bool]
    tree: BinTree = None


# Check if the tree is empty
def is_empty(bst: BinarySearchTree) -> bool:
    return bst.tree is None

# Insert helper
def _insert_node(node: BinTree, value: Any, comes_before: Callable[[Any, Any], bool]) -> BinTree:
    if node is None:
        return BTNode(None, None, value)
    if comes_before(value, node.value):
        return BTNode(_insert_node(node.left, value, comes_before), node.right, node.value)
    elif comes_before(node.value, value):
        return BTNode(node.left, _insert_node(node.right, value, comes_before), node.value)
    else:
        return BTNode(node.left, _insert_node(node.right, value, comes_before), node.value)

def insert(bst: BinarySearchTree, value: Any) -> BinarySearchTree:
    return BinarySearchTree(bst.comes_before, _insert_node(bst.tree, value, bst.comes_before))

# Lookup helper
def _lookup_node(node: BinTree, value: Any, comes_before: Callable[[Any, Any], bool]) -> bool:
    if node is None:
        return False
    if comes_before(value, node.value):
        return _lookup_node(node.left, value, comes_before)
    elif comes_before(node.value, value):
        return _lookup_node(node.right, value, comes_before)
    else:
        return True

def lookup(bst: BinarySearchTree, value: Any) -> bool:
    return _lookup_node(bst.tree, value, bst.comes_before)

# Delete helper
def _delete_node(node: BinTree, value: Any, comes_before: Callable[[Any, Any], bool]) -> BinTree:
    if node is None:
        return None
    if comes_before(value, node.value):
        return BTNode(_delete_node(node.left, value, comes_before), node.right, node.value)
    elif comes_before(node.value, value):
        return BTNode(node.left, _delete_node(node.right, value, comes_before), node.value)
    else:
        if node.left is None:
            return node.right
        elif node.right is None:
            return node.left
        else:
            succ = node.right
            while succ.left is not None:
                succ = succ.left
            return BTNode(node.left, _delete_node(node.right, succ.value, comes_before), succ.value)

def delete(bst: BinarySearchTree, value: Any) -> BinarySearchTree:
    return BinarySearchTree(bst.comes_before, _delete_node(bst.tree, value, bst.comes_before))

# Compute height of tree
def height(bst: BinarySearchTree) -> int:
    def _height(node: BinTree) -> int:
        if node is None:
            return 0
        return 1 + max(_height(node.left), _height(node.right))
    return _height(bst.tree)
