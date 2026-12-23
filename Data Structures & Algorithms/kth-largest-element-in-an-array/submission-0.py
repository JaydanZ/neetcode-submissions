import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # given a unsorted integer array and integer k
        # return the kth largest element in the array

        # kth largest element, we mean the kth largest element in the sorted order, not the kth distinct element.

        # observations
        # k can be between 1 and nums.length and less than or equal to 10000
        # nums[i] can be between -1000 and 1000

        # brute force:
        # loop through array and then for each number check if it is bigger than the k numbers in a k sized array, if it is bigger than one of them, replace that number

        # optimal approach
        # since we only care about the kth largest element, this points to using a heap, specifically a min heap of size K
        # using the nums array, heapify it
        # then if len(heap) is greater than K, run a loop to pop off the heap until the length matches K
        # then return the first element in the heap (which will be the kth largest element)

        heap = nums[:]
        heapq.heapify(heap)
        n = len(heap)

        # check if len of heap is greater than K
        for i in range(n-k):
            heapq.heappop(heap)

        return heap[0]