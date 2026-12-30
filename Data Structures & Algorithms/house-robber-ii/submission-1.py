class Solution:
    def rob(self, nums: List[int]) -> int:
        # given array nums
        # nums[i] represents the amount of money ith house has
        # houses are arranged in a circle, i.e. nums[-1] and nums[0] are neighbors
        # we cannot rob two adjacent houses (i.e. we need to either take the money and skip the next house, or skip current house and jump to the next)
        # return the max amount of money we can rob

        # observations
        # we can start with recursion
        # we are always making two decisions (either take and skip next house, or skip current and take next)
        # problem is that the first and last house are neighbors. So if we take the first house, we can never take the last house
        # if we take the last house, we must ensure we haven't taken the first house
        # base cases at beginning, take 1st house or take 2nd house

        # recursive approach
        # def calc_max(houses):
        #     n = len(houses)
        #     if n == 1:
        #         return houses[0]
        #     if n == 2:
        #         return max(houses[0], houses[1])
            
        #     if len(nums) == 1:
        #         return nums[0]

        #     return max(houses[n - 1] + calc_max(houses[:-2]), calc_max(houses[:-1]))

        # return max(calc_max(nums[1:]), calc_max(nums[:-1]))

        # bottom up dp approach

        def calc_max(houses):
            n = len(houses)

            if n == 1:
                return houses[0]
            if n == 2:
                return max(houses[0], houses[1])

            if len(nums) == 1:
                return nums[0]

            dp = [0]*n
            dp[0] = houses[0]
            dp[1] = max(houses[0], houses[1])

            for i in range(2, n):
                dp[i] = max(houses[i] + dp[i - 2], dp[i - 1])
            return dp[-1]

        return max(calc_max(nums[1:]), calc_max(nums[:-1]))