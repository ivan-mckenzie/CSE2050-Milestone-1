class PriorityEntry:
    """Stores one item, its priority, and the order it was inserted in"""
    def __init__(self, item, priority):
        """Creates an entry with the given item and priority"""
        self.item = item
        self.priority = priority
        self.sequence = 0
class HeapPriorityQueue:
    """priority queue where smaller priority numbers come out first"""
    def __init__(self):
        """Creates an empty heap and starts the insertion counter at zero"""
        self._heap = []
        self._counter = 0
    def __len__(self):
        """Returns the number of entries in the queue"""
        return len(self._heap)
        
    def is_empty(self):
        """Returns true when the queue has no entries"""
        return len(self._heap) == 0

    def _comes_before(self, i, j):
        """Returns true when the entry at index i should leave the heap before index j"""
        first = self._heap[i]
        second = self._heap[j]
        if first.priority != second.priority:
            return first.priority < second.priority
        return first.sequence < second.sequence

    def _swap(self, i, j):
        """Swaps the entries at two heap indexes"""
        temp = self._heap[i]
        self._heap[i] = self._heap[j]
        self._heap[j] = temp

    def _upheap(self, index):
        """Moves an entry up until the min-heap property is restored"""
        while index > 0:
            parent = (index - 1) // 2
            if self._comes_before(index, parent):
                self._swap(index, parent)
                index = parent
            else:
                break

    def _downheap(self, index):
        """Moves an entry down until the min-heap property is restored"""
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index
            if left < len(self._heap) and self._comes_before(left, smallest):
                smallest = left
            if right < len(self._heap) and self._comes_before(right, smallest):
                smallest = right
            if smallest == index:
                break
            self._swap(index, smallest)
            index = smallest

    def insert(self, item, priority):
        """Adds an item with priority 1, 2, or 3 and restores heap order"""
        if priority not in (1, 2, 3):
            raise ValueError(f"Priority must be 1, 2, or 3, got {priority}")
        self._counter += 1
        entry = PriorityEntry(item, priority)
        entry.sequence = self._counter
        self._heap.append(entry)
        self._upheap(len(self._heap) - 1)

    def find_min(self):
        """Returns the highest priority item without removing it"""
        if len(self._heap) == 0:
            return None
        return self._heap[0].item

    def remove_min(self):
        """Removes and returns the highest priority item"""
        if len(self._heap) == 0:
            return None
        top = self._heap[0]
        last = self._heap.pop()
        if len(self._heap) > 0:
            self._heap[0] = last
            self._downheap(0)
        return top.item