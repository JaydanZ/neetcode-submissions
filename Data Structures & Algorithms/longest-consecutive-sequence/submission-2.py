class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Given an array of integers nums
        # return the length of the longest consecutive sequence of elements that can be formed
        # A consecutive sequence is a sequence of elements in which each element is exactly 1 greater than the previous element
        # The elements do not have to be consecutive in the original array
        # You must write an algorithm that runs in O(n) time
        # 0 <= nums.length <= 100,000
        # -10^9 <= nums[i] <= 10^9

        # observations
        # since we need an algorithm that runs in o(n) time, we cannot sort
        # the elements are not always in order
        # there can be duplicate nums

        # approach
        # what if we use a set, loop through the array and store all non duplicates
        # i.e. {2,20,4,19,3,5}
        # we make another valid set
        # keep track of max sequence and current sequence
        
        maxSequence = 0

        # convert the array to a set
        numsSet = set(nums)

        # loop through set
        for num in numsSet:
            if (num - 1) not in numsSet:
                # beginning of sequence
                currSequence = 1
                while num + currSequence in numsSet:
                    currSequence += 1
                maxSequence = max(maxSequence, currSequence)
        return maxSequence

