class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # given an array of distinct integers nums
        # and a target integer target

        # return a list of all unique combinations of nums where the chosen numbers sum to target 
        # since we need all combos, points to recursive backtracking

        # The same number may be chosen from nums an unlimited number of times
        # nums = [2,5,6,9]
        # we can use 2 twice to help us achieve target 9
        # we can also use the target number itself if it exists in nums (i.e. target = 9, nums[3] = 9)

        # Two combinations are the same if the frequency of each of the chosen numbers is the same, otherwise they are different
        # combo1 = [2,2,5] combo2 = [5,2,2]: these are the same

        # return the combinations in any order and the order of the numbers in each combination can be in any order
        # return order does not matter

        # decisions we are making:
        # chose the number itself or don't chose the number and move on

        # we need to use 2 lists: res[] and sol[]
        
        # calculating:
        # backtrack(i)
        #   if i == len(nums):
        #       
        #       res.append(sol[:])
        #       return
        #   don't choose
        #   backtrack(i+1)
        #   chose num
        #   sol.append(nums[i])
        #   backtrack(i)
        #   sol.pop()
        #
        # backtrack(0)
        # return res

        res = []
        sol = []
        nums.sort()

        def backtrack(i):
            copy = sol[:]
            if sum(copy) > target or i == len(nums):
                return

            if sum(copy) == target:
                res.append(sol[:])
                return
            
            # don't choose
            backtrack(i+1)

            # choose num
            sol.append(nums[i])
            backtrack(i)
            sol.pop()

        backtrack(0)
        return res
