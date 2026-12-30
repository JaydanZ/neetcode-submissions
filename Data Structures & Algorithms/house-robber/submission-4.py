class Solution:
    def rob(self, nums: List[int]) -> int:
        # our two decisions at the beginning
        # take the money at the house or skip it
        # those are our base cases i.e. if i == 0, return nums[0], if i == 1, return max(nums[0], nums[1])
        # for the entire problem we are always asking if we should take or not take
        # if we do take we must skip the next house (i.e. nums[i] + f(i - 2))
        # if we do not take, we must jump to the next house
        # then we return the max take
        # but since recursion will be too slow, we need to optimize
        # we can start with top down dynamic programming (memoization)

        n = len(nums)

        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])

        memo = {1: nums[0], 2: max(nums[0], nums[1])}

        def max_count(i):
            if i in memo:
                return memo[i]
            else:
                memo[i] = max(nums[i - 1] + max_count(i - 2), max_count(i - 1))
                return memo[i]

        return max_count(n)