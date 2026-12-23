class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # all the integers in the list nums are going to be unique
        # nums.length is between 1 - 10
        # nums[i] -10 and 10
        # return all possible subsets of nums
        # all possible: sounds like we need to utilize recursive backtracking
        # make a decision
        # recursive call
        # check base case
        # undo decision

        # decision: pick num or don't pick
        # psudo code: res[], sol[]
        # def backtracking(i)
        #   if i == len(nums)
        #       res.append(sol[:])
        #       return
        #   don't pick num
        #   backtracking(i+1)
        #   pick num
        #   sol.append(nums[i])
        #   backtracking(i+1)
        #   sol.pop()

        # return res

        res = []
        sol = []

        def backtracking(i):
            if i == len(nums):
                res.append(sol[:])
                return
            
            # don't pick num
            backtracking(i+1)

            # pick num
            sol.append(nums[i])
            backtracking(i+1)
            sol.pop()
        
        backtracking(0)
        return res
        
        # time: O(2n)
        # space: O(n)

