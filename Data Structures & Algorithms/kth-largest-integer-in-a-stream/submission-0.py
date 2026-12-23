import heapq
class KthLargest:
    # since we need the kth largest integer, we need to utilize a heap (specifically a min heap)
    # in the init function, we need to initalize the min heap and pop until the length of the heap is K
    # if K is greater than the length of the heap, do not pop

    # for add func, we need to run the heappushpop method on our heap since we need to pop the smallest value and return it

    def __init__(self, k: int, nums: List[int]):
        self.heap = nums[:]
        self.k = k

        heapq.heapify(self.heap)
        n = len(self.heap)
        
        # remove k elements from heap
        if k >= n:
            return
        for i in range(n - k):
            heapq.heappop(self.heap)
        

    def add(self, val: int) -> int:
        # run heappop
        # then get the length of our heap
        # then check if k is less than our length
        # if yes, means we have to pop from our heap
        # then return the value at the top of our heap

        heapq.heappush(self.heap, val)
        n = len(self.heap)
        if self.k < n:
            heapq.heappop(self.heap)
        
        return self.heap[0]
