class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # given an array of integers cost
        # cost[i] = cost of taking a step from the ith floor of a staircase
        # After paying the cost, you can step to either the (i + 1)th floor or the (i + 2)th floor
        # can choose to start at the index 0 or the index 1 floor
        # return the minimum cost to reach the top of the staircase (i.e. reaching the last index in cost)
        # 2 <= cost.length <= 100
        # 0 <= cost[i] <= 100

        # observations
        # at the beginning, we can make 2 decisions (i.e start at index 0 or index 1)
        # then when we are climbing the stairs, we can make another 2 decisions (i + 1) or (i + 2)
        
        # approach
        # we can start with recursion
        # we will call our func f(i) with f(0) and f(1) to start (representing our two possible starting positions)
        # in our recursion call, our check to break out will be if n >= len(cost) (invalid path)
        # then we need to check if we've reached the end of our cost list and return our total cost for this path
        # need to calculate our current cost: curCost += cost[i]
        # then do our recursion: min(f(i + 1), f(i + 2))

        # if we are given a very large cost list, recursion will no longer be efficient
        # we need to optimize
        # one way we can do this is by applying top down dynamic programming (memoization)
        # we need to store our base cases in our memo map


        n = len(cost)
        memo = {0:0, 1:0}

        def f(i):
            if i < 2:
                # we don't need to pay since this represents our two starting pos
                return 0 
            if i in memo:
                return memo[i]
            else:
                memo[i] = min(cost[i - 2] + f(i - 2), cost[i - 1] + f(i - 1))
                return memo[i]

        return f(n)