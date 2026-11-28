from __future__ import annotations


class DuplicateNodeError(ValueError):
    pass


class MaxDepthExceededError(ValueError):
    pass


class Node:
    def __init__(self, value: int) -> None:
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None


class BinarySearchTree:
    MAX_LEVELS = 4

    def __init__(self) -> None:
        self.root: Node | None = None

    def insert(self, value: int) -> None:
        if self.root is None:
            self.root = Node(value)
            return

        current = self.root
        level = 1

        while True:
            if value == current.value:
                raise DuplicateNodeError(
                    f"The value {value} already exists in the tree."
                )

            if value < current.value:
                if current.left is None:
                    prospective_level = level + 1
                    if prospective_level > self.MAX_LEVELS:
                        raise MaxDepthExceededError(
                            f"Inserting {value} would exceed level "
                            f"{self.MAX_LEVELS}."
                        )
                    current.left = Node(value)
                    return
                current = current.left
            else:
                if current.right is None:
                    prospective_level = level + 1
                    if prospective_level > self.MAX_LEVELS:
                        raise MaxDepthExceededError(
                            f"Inserting {value} would exceed level "
                            f"{self.MAX_LEVELS}."
                        )
                    current.right = Node(value)
                    return
                current = current.right

            level += 1

    def search(self, value: int) -> tuple[bool, list[int]]:
        path: list[int] = []
        current = self.root

        while current is not None:
            path.append(current.value)
            if value == current.value:
                return True, path
            if value < current.value:
                current = current.left
            else:
                current = current.right

        return False, path

    def clear(self) -> None:
        self.root = None

    def preorder(self) -> list[int]:
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is None:
                return
            result.append(node.value)
            visit(node.left)
            visit(node.right)

        visit(self.root)
        return result

    def inorder(self) -> list[int]:
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is None:
                return
            visit(node.left)
            result.append(node.value)
            visit(node.right)

        visit(self.root)
        return result

    def postorder(self) -> list[int]:
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is None:
                return
            visit(node.left)
            visit(node.right)
            result.append(node.value)

        visit(self.root)
        return result

    def count_nodes(self) -> int:
        def count(node: Node | None) -> int:
            if node is None:
                return 0
            return 1 + count(node.left) + count(node.right)

        return count(self.root)

    def get_height(self) -> int:
        def height(node: Node | None) -> int:
            if node is None:
                return 0
            return 1 + max(height(node.left), height(node.right))

        return height(self.root)

    def get_root_value(self) -> int | None:
        if self.root is None:
            return None
        return self.root.value
