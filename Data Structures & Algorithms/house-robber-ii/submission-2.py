class Solution:
    def rob(self, nums: List[int]) -> int:
        # the first and last houses are neighbors
        # if we take the first house, we cannot take the last and vice versa
        # we also cannot rob two adjacent houses
        # we must return the max amount of money we can take

        # at the beginning, we can make two choices
        # to start with the path of taking the first house and skipping the last (i.e. nums[:-1])
        # and to start with skipping the first house and taking the last (i.e. nums[1:])
        # then afterwards, we will continue with our decisions of either taking and skipping the next house
        # or skipping the current house and then taking the next

        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[1], nums[0])

        def calc_max(houses):
            n = len(houses)

            dp = [0] * n
            dp[0] = houses[0]
            dp[1] = max(houses[1], houses[0])

            for i in range(2, n):
                dp[i] = max(houses[i] + dp[i - 2], dp[i - 1])
            
            return dp[-1]

        return max(calc_max(nums[1:]), calc_max(nums[:-1]))