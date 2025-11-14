import sys
import unittest
from typing import *
from dataclasses import dataclass
import math 
import time
import matplotlib.pyplot as plt
import numpy as np
import random
sys.setrecursionlimit(10**6)
from bst import *
TREES_PER_RUN = 10000  # adjust if too slow

# Generate a random BST of n floats
def random_tree(n: int) -> BinarySearchTree:
    bst = BinarySearchTree(lambda a, b: a < b)
    for _ in range(n):
        bst = insert(bst, random.random())
    return bst

# Average height of random trees
def average_height_graph(n_max: int) -> None:
    N_values = np.linspace(0, n_max, 50, dtype=int)
    avg_heights = []

    for n in N_values:
        heights = [height(random_tree(n)) for _ in range(TREES_PER_RUN)]
        avg_heights.append(sum(heights)/TREES_PER_RUN)

    plt.plot(N_values, avg_heights, label="Average Tree Height")
    plt.xlabel("Number of Nodes (N)")
    plt.ylabel("Average Height")
    plt.title("Average Height of Random BSTs")
    plt.grid(True)
    plt.legend()
    plt.show()

# Average insertion time of a value
def insertion_time_graph(n_max: int) -> None:
    N_values = np.linspace(0, n_max, 50, dtype=int)
    avg_times = []

    for n in N_values:
        start = time.time()
        for _ in range(TREES_PER_RUN):
            bst = random_tree(n)
            insert(bst, random.random())
        end = time.time()
        avg_times.append((end - start)/TREES_PER_RUN)

    plt.plot(N_values, avg_times, label="Average Insertion Time")
    plt.xlabel("Number of Nodes (N)")
    plt.ylabel("Time per Insert (s)")
    plt.title("Insertion Time vs BST Size")
    plt.grid(True)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    n_max_height = 30
    n_max_insert = 30

    average_height_graph(n_max_height)
    insertion_time_graph(n_max_insert)
