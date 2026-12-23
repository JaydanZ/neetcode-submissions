class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # given an array of integers candidates, which may contain duplicates
        # so can be like [2,2,3,3,....]

        # and a target integer target

        # return a list of all unique combinations of candidates where the chosen numbers sum to target
        # unique means we can't use the same element twice in a combo
        # but can be the same value due to duplicates

        # since we need all combos, points to recursive backtracking

        # Each element from candidates may be chosen at most once within a combination
        # right since no duplicates

        # The solution set must not contain duplicate combinations
        # i.e. combo1 = [2,2,5] combo2 = [5,2,2] is a duplicate solution, doesn't work
        # but combo1 = [1,2,4] and combo2 = [2,5] works since the frequency of numbers matters

        # You may return the combinations in any order and the order of the numbers in each combination can be in any order
        # order does not matter for result

        # decisions we are making
        # we use number or don't use number

        # if total (total + candidates[i]) is > target or i == len(candidates)
        #   return

        # if total == target
        #   res.append(sol[:])
        #   return

        # dont pick num
        # backtrack(i+1, total)

        # pick num
        # sol.append(candidates[i])
        # backtrack(i+1, total + candidates[i])
        # sol.pop()

        res = []
        sol = []
        candidates.sort()

        def backtrack(i, total):
            if total == target:
                res.append(sol[:])
                return

            if total > target or i == len(candidates):
                return

            # pick num
            sol.append(candidates[i])
            backtrack(i+1, total + candidates[i])
            sol.pop()

            # check for identical nums so we can avoid identical branches
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1

            # don't pick num
            backtrack(i+1, total)

        backtrack(0, 0)
        return res

        # time: o(2**n)
        # space: o(n)