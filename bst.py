def _weight(node):
    """Returns the subtree weight of a node, or 0 for an empty subtree"""
    if node is None:
        return 0
    return node.weight


class BSTNode:
    """Node of a binary search tree keyed by price, storing a list of products at that price"""
    def __init__(self, key, value):
        """Creates a node with a key, a value list, no children, and a subtree weight of 1"""
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.weight = 1

    def _update_weight(self):
        """Recomputes this node's weight from its children"""
        self.weight = 1 + _weight(self.left) + _weight(self.right)

    def get(self, key):
        """Returns the node with the given key, raises KeyError if it is not in the tree"""
        node = self
        while node is not None:
            if key == node.key:
                return node
            elif key < node.key:
                node = node.left
            else:
                node = node.right
        raise KeyError(key)

    def put(self, key, value):
        """Inserts a key and its value list, rotating if one side becomes 4x heavier, returns the subtree root"""
        if key == self.key:
            # duplicate price: keep the products together in this node
            self.value.extend(value)
            return self

        if key < self.key:
            if self.left is None:
                self.left = BSTNode(key, value)
            else:
                self.left = self.left.put(key, value)
        else:
            if self.right is None:
                self.right = BSTNode(key, value)
            else:
                self.right = self.right.put(key, value)
        self._update_weight()

        # compare weight + 1 on each side so an empty side counts as 1 and small trees don't rotate
        left_weight = _weight(self.left) + 1
        right_weight = _weight(self.right) + 1
        if left_weight >= 4 * right_weight:
            return self.rotate_right(None)
        if right_weight >= 4 * left_weight:
            return self.rotate_left(None)
        return self

    def floor(self, key):
        """Returns the node with the greatest key <= key, or None if there is none"""
        best = None
        node = self
        while node is not None:
            if key == node.key:
                return node
            elif key < node.key:
                node = node.left
            else:
                # node.key < key, so it is a candidate; look right for a closer one
                best = node
                node = node.right
        return best

    def ceil(self, key):
        """Returns the node with the smallest key >= key, or None if there is none"""
        best = None
        node = self
        while node is not None:
            if key == node.key:
                return node
            elif key > node.key:
                node = node.right
            else:
                # node.key > key, so it is a candidate; look left for a closer one
                best = node
                node = node.left
        return best

    def remove(self, key):
        """Removes the key while keeping BST order, returns the new subtree root or None if empty"""
        if key < self.key:
            if self.left is not None:
                self.left = self.left.remove(key)
        elif key > self.key:
            if self.right is not None:
                self.right = self.right.remove(key)
        else:
            # zero or one child: the child takes this node's place
            if self.left is None:
                return self.right
            if self.right is None:
                return self.left
            # two children: copy the in-order predecessor (max of left side) here, then remove it from the left side
            predecessor = self.left
            while predecessor.right is not None:
                predecessor = predecessor.right
            self.key = predecessor.key
            self.value = predecessor.value
            self.left = self.left.remove(predecessor.key)
        self._update_weight()
        return self

    def rotate_left(self, parent):
        """Rotates this node left so its right child becomes the subtree root, reconnecting to parent"""
        new_root = self.right
        self.right = new_root.left
        new_root.left = self
        self._update_weight()
        new_root._update_weight()
        if parent is not None:
            if parent.left is self:
                parent.left = new_root
            else:
                parent.right = new_root
            parent._update_weight()
        return new_root

    def rotate_right(self, parent):
        """Rotates this node right so its left child becomes the subtree root, reconnecting to parent"""
        new_root = self.left
        self.left = new_root.right
        new_root.right = self
        self._update_weight()
        new_root._update_weight()
        if parent is not None:
            if parent.left is self:
                parent.left = new_root
            else:
                parent.right = new_root
            parent._update_weight()
        return new_root
