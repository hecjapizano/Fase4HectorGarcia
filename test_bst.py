"""Tests for the binary search tree implementation."""

import unittest

from bst import BinarySearchTree, DuplicateNodeError, MaxDepthExceededError


class BinarySearchTreeTests(unittest.TestCase):
    """Verify core binary search tree behavior."""

    def test_insert_search_and_traversals(self) -> None:
        tree = BinarySearchTree()
        for value in (10, 5, 15, 3, 7):
            tree.insert(value)

        self.assertEqual(tree.search(7), (True, [10, 5, 7]))
        self.assertEqual(tree.search(12), (False, [10, 15]))
        self.assertEqual(tree.preorder(), [10, 5, 3, 7, 15])
        self.assertEqual(tree.inorder(), [3, 5, 7, 10, 15])
        self.assertEqual(tree.postorder(), [3, 7, 5, 15, 10])

    def test_duplicate_value_is_rejected(self) -> None:
        tree = BinarySearchTree()
        tree.insert(8)
        with self.assertRaises(DuplicateNodeError):
            tree.insert(8)

    def test_level_five_is_rejected(self) -> None:
        tree = BinarySearchTree()
        for value in (10, 5, 3, 2):
            tree.insert(value)

        with self.assertRaises(MaxDepthExceededError):
            tree.insert(1)
        found, path = tree.search(1)
        self.assertFalse(found)
        self.assertEqual(path, [10, 5, 3, 2])

    def test_statistics_and_clear(self) -> None:
        tree = BinarySearchTree()
        self.assertEqual(tree.get_height(), 0)
        self.assertIsNone(tree.get_root_value())

        for value in (10, 5, 15):
            tree.insert(value)

        self.assertEqual(tree.count_nodes(), 3)
        self.assertEqual(tree.get_height(), 2)
        self.assertEqual(tree.get_root_value(), 10)

        tree.clear()
        self.assertEqual(tree.count_nodes(), 0)
        self.assertEqual(tree.get_height(), 0)
        self.assertIsNone(tree.get_root_value())


if __name__ == "__main__":
    unittest.main()
