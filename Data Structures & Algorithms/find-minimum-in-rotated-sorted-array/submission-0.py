class Solution:
    def findMin(self, nums: List[int]) -> int:
        # since sorted array, we can utilize binary search (o log n) time
        # all unique values
        # need to think of how we are going to use M (result of binary search algorithm) to help us find the answer
        # typical binary search alg: M = (l + r) / 2
        # if nums[M] is greater than nums[L] - l = m + 1
        # if nums[M] is less than nums[L] = r = m - 1
        # if nums[L] or nums[R] = M, we've found our minimum, return val

        l = 0
        r = len(nums) - 1
        res = nums[0]

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break

            m = int((l+r) / 2)
            res = min(res, nums[m])
            if nums[m] >= nums[l]:
                l = m + 1  
            else:
                r = m - 1
        return res