# Homework 5: The Top-K Countdown - MinHeap.
#
# Copy in your completed MinHeap class from Lab 10 (test_triage.py) --
# insert, _sift_up, _sift_down, and extract_min all need to already
# work correctly before you start heapify/find_k_largest in top_k.py.


class MinHeap:
    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def insert(self, value):
        # TODO: paste your Lab 10 solution
        raise NotImplementedError

    def _sift_up(self, index):
        # TODO: paste your Lab 10 solution
        raise NotImplementedError

    def _sift_down(self, index):
        # TODO: paste your Lab 10 solution
        raise NotImplementedError

    def extract_min(self):
        # TODO: paste your Lab 10 solution
        raise NotImplementedError
