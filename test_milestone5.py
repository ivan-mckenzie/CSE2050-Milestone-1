import unittest

from bst import BSTNode
from priority_queue import PriorityEntry, HeapPriorityQueue
from product import Product
from customer import Customer
from store import Store


def make_tree():
    """Returns a balanced tree with keys 50, 30, 70, 20, 40, 60, 80"""
    root = BSTNode(50, ["fifty"])
    root = root.put(30, ["thirty"])
    root = root.put(70, ["seventy"])
    root = root.put(20, ["twenty"])
    root = root.put(40, ["forty"])
    root = root.put(60, ["sixty"])
    root = root.put(80, ["eighty"])
    return root


class TestBST(unittest.TestCase):
    """Tests for BSTNode get, put, floor, ceil, and remove"""
    def test_get_found(self):
        self.assertEqual(make_tree().get(40).key, 40)

    def test_get_missing_raises(self):
        with self.assertRaises(KeyError):
            make_tree().get(45)

    def test_floor(self):
        self.assertEqual(make_tree().floor(65).key, 60)
        self.assertEqual(make_tree().floor(50).key, 50)
        self.assertIsNone(make_tree().floor(10))

    def test_ceil(self):
        self.assertEqual(make_tree().ceil(65).key, 70)
        self.assertEqual(make_tree().ceil(50).key, 50)
        self.assertIsNone(make_tree().ceil(90))

    def test_duplicate_price_values(self):
        root = BSTNode(10, ["first"])
        root = root.put(10, ["second"])
        self.assertEqual(root.value, ["first", "second"])
        self.assertEqual(root.weight, 1)

    def test_remove_leaf(self):
        root = make_tree().remove(20)
        with self.assertRaises(KeyError):
            root.get(20)
        self.assertEqual(root.get(30).left, None)

    def test_remove_one_child(self):
        root = BSTNode(50, ["a"])
        root = root.put(30, ["b"])
        root = root.put(20, ["c"])
        root = root.remove(30)
        self.assertEqual(root.left.key, 20)

    def test_remove_two_children(self):
        root = make_tree().remove(30)
        self.assertEqual(root.get(40).key, 40)
        self.assertEqual(root.get(20).key, 20)
        with self.assertRaises(KeyError):
            root.get(30)

    def test_remove_missing_key_changes_nothing(self):
        root = make_tree().remove(45)
        self.assertEqual(root.get(50).key, 50)


class TestRotations(unittest.TestCase):
    """Tests for left and right rotations"""
    def test_rotate_left(self):
        node = BSTNode(10, ["a"])
        node.right = BSTNode(20, ["b"])
        new_root = node.rotate_left(None)
        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertIsNone(new_root.right)

    def test_rotate_right(self):
        node = BSTNode(20, ["a"])
        node.left = BSTNode(10, ["b"])
        new_root = node.rotate_right(None)
        self.assertEqual(new_root.key, 10)
        self.assertEqual(new_root.right.key, 20)
        self.assertIsNone(new_root.left)

    def test_put_triggers_left_rotation(self):
        root = BSTNode(10, ["a"])
        for key in [20, 30, 40, 50]:
            root = root.put(key, ["x"])
        self.assertEqual(root.key, 20)

    def test_put_triggers_right_rotation(self):
        root = BSTNode(50, ["a"])
        for key in [40, 30, 20, 10]:
            root = root.put(key, ["x"])
        self.assertEqual(root.key, 40)


class TestHeapPriorityQueue(unittest.TestCase):
    """Tests for the heap backed priority queue"""
    def test_insert_and_find_min(self):
        pq = HeapPriorityQueue()
        pq.insert("Standard", 3)
        pq.insert("Overnight", 1)
        self.assertEqual(pq.find_min(), "Overnight")
        self.assertEqual(len(pq), 2)

    def test_remove_min_order(self):
        pq = HeapPriorityQueue()
        pq.insert("A", 3)
        pq.insert("B", 1)
        pq.insert("C", 2)
        pq.insert("D", 1)
        self.assertEqual(pq.remove_min(), "B")
        self.assertEqual(pq.remove_min(), "D")
        self.assertEqual(pq.remove_min(), "C")
        self.assertEqual(pq.remove_min(), "A")
        self.assertTrue(pq.is_empty())

    def test_empty_queue(self):
        pq = HeapPriorityQueue()
        self.assertTrue(pq.is_empty())
        self.assertIsNone(pq.find_min())
        self.assertIsNone(pq.remove_min())
        self.assertEqual(len(pq), 0)

    def test_duplicate_priorities_keep_insertion_order(self):
        pq = HeapPriorityQueue()
        pq.insert("first", 2)
        pq.insert("second", 2)
        pq.insert("third", 2)
        self.assertEqual(pq.remove_min(), "first")
        self.assertEqual(pq.remove_min(), "second")
        self.assertEqual(pq.remove_min(), "third")

    def test_invalid_priority_raises(self):
        pq = HeapPriorityQueue()
        with self.assertRaises(ValueError):
            pq.insert("bad", 5)

    def test_entry_stores_values(self):
        entry = PriorityEntry("order", 2)
        self.assertEqual(entry.item, "order")
        self.assertEqual(entry.priority, 2)


class TestStoreMilestone5(unittest.TestCase):
    """Integration tests for price queries and priority order processing"""
    def setUp(self):
        self.store = Store()
        self.store.add_product(Product("P100", "Keyboard", 50.0))
        self.store.add_product(Product("P200", "Mouse", 25.0))
        self.store.add_product(Product("P300", "Headphones", 80.0))

    def test_find_at_or_below_price(self):
        self.assertEqual(self.store.find_product_at_or_below_price(60).get_id(), "P100")
        self.assertEqual(self.store.find_product_at_or_below_price(25).get_id(), "P200")
        self.assertIsNone(self.store.find_product_at_or_below_price(10))

    def test_find_at_or_above_price(self):
        self.assertEqual(self.store.find_product_at_or_above_price(60).get_id(), "P300")
        self.assertEqual(self.store.find_product_at_or_above_price(25).get_id(), "P200")
        self.assertIsNone(self.store.find_product_at_or_above_price(100))

    def test_price_queries_on_empty_store(self):
        store = Store()
        self.assertIsNone(store.find_product_at_or_below_price(10))
        self.assertIsNone(store.find_product_at_or_above_price(10))

    def test_invalid_priority_and_unknown_order(self):
        self.assertFalse(self.store.add_priority_order("O999", 1))
        self.assertFalse(self.store.add_priority_order("O1", 5))

    def test_priority_order_processing(self):
        self.store.add_customer(Customer("C100", "person1"))
        self.store.find_customer("C100").get_cart().add_product(Product("P1", "A", 1.0))
        order = self.store.checkout("C100")
        self.assertTrue(self.store.add_priority_order(order.get_id(), 1))
        self.assertEqual(self.store.process_priority_order().get_id(), order.get_id())
        self.assertIsNone(self.store.process_priority_order())

    def test_rush_order_not_processed_again_as_normal(self):
        self.store.add_customer(Customer("C1", "person1"))
        self.store.add_customer(Customer("C2", "person2"))
        self.store.find_customer("C1").get_cart().add_product(Product("P1", "A", 1.0))
        rush = self.store.checkout("C1")
        self.store.find_customer("C2").get_cart().add_product(Product("P2", "B", 2.0))
        normal = self.store.checkout("C2")
        self.assertTrue(self.store.add_priority_order(rush.get_id(), 2))
        self.assertFalse(self.store.add_priority_order(rush.get_id(), 1))
        self.assertEqual(self.store.process_next_order().get_id(), normal.get_id())
        self.assertIsNone(self.store.process_next_order())
        self.assertEqual(self.store.process_priority_order().get_id(), rush.get_id())

    def test_same_price_products_share_node(self):
        self.store.add_product(Product("P400", "Pad", 50.0))
        self.assertEqual(self.store.find_product_at_or_below_price(50).get_id(), "P100")
        self.assertEqual(self.store.find_product_at_or_above_price(30).get_id(), "P100")

    def test_m4_methods_still_work(self):
        self.assertEqual(self.store.find_product("P100").get_name(), "Keyboard")
        self.store.merge_sort_products()
        self.assertEqual(self.store.quick_select_product(1).get_id(), "P100")


if __name__ == '__main__':
    unittest.main()