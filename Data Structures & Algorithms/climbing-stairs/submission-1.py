class Solution:
    def climbStairs(self, n: int) -> int:
        # given an integer n (representing the number of steps to reach the top of the staircase)
        # can climb with either 1 or 2 steps at a time
        # return the number of distict ways to climb to the top of the staircase

        # observations
        # 1 <= n <= 45
        # we are also given base cases (i.e if n = 2, there will always be two distict ways)
        # we can choose to either jump 1 step at a time or 2 steps at a time
        # for example, if n = 2, since we can take either 1 step at a time or 2 steps at a time, there will be two distict ways we can reach the top
        
        # approach
        # we can use recursion to figure out all possible ways to reach the top
        # helper func f(x)
        # if x != n
        # return f(x + 1), f(x + 2)
        # else
        # increment numOfDistictWays

        # but if we're given a very large n, recursion will be too slow
        # so we need to optimize
        # first approach, we can do top down dynamic programming (memoization)

        memo = {1:1,2:2}

        def f(n):
            if n in memo:
                return memo[n]
            else:
                memo[n] = f(n - 1) + f(n - 2)
                return memo[n]
        
        return f(n)

        #time: o(n)
        #space: o(n)