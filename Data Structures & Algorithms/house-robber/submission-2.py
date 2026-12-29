class Solution:
    def rob(self, nums: List[int]) -> int:
        # given an integer array nums where nums[i] represents the amount of money the ith house has
        # The houses are arranged in a straight line
        # i.e. the ith house is the neighbor of the (i-1)th and (i+1)th house
        # you cannot rob two adjacent houses because the security system will automatically alert the police
        # Return the maximum amount of money you can rob without alerting the police

        # observations
        # since we cannot rob two adjacent houses, we need to make 2 decisions
        # should we rob the house or skip the house
        # if we rob the house that looks like: increment our total money count at I then do i + 2 (f(i - 2))
        # if we skip the house, we do I + 1 (nums[i] + f(i - 1))
        
        # approach
        # we can start with recursion
        # we will run recursion for our helper func and get the max of each path we make, then return that max
        # what are our base cases?
        # base cases are we start with taking the first index (0) or skip and take the next index (1)
        # but since we can be given a very large amount of nums, basic recursion won't work
        
        # we need to use top down dynamic programming (memoization)

        n = len(nums)

        if n == 1:
            return nums[0]

        if n == 2:
            return max(nums[0], nums[1])

        memo = {0: nums[0], 1: max(nums[0], nums[1])}
        
        def count_take(i):
            if i in memo:
                return memo[i]
            else:
                memo[i] = max(count_take(i - 1) , nums[i] + count_take(i - 2))
                return memo[i]

        return count_take(n-1)