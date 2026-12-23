class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # brute force
        # nums will always have a value
        # a number in the array can be positive or negative
        # we should use a hashmap to contain the frequency of the integers in the array
        # after getting the frequency, we need to run another loop to pull out the top k frequent integers
        # then return those integers
        
        # to get the optimal solution, we need to use a bucket sort algorithm
        # calculate the frequency of nums using the hashmap
        # then run another loop to check the nums frequency and add them to the buckets list based on their frequency
        # then run another loop to pull K nums starting from n and return those nums

        hashmap = {}
        numsLength = len(nums)
        buckets = list([] for _ in range(numsLength))
        res = list()

        # calculate frequency
        for num in nums:
            if num in hashmap:
                curNum = hashmap[num]
                hashmap[num] = curNum + 1
            else:
                hashmap[num] = 1
        
        # add nums to bucket list based on frequency
        for num, freq in hashmap.items():
            buckets[freq - 1].append(num)
        
        for i, freq in reversed(list(enumerate(buckets))):
            if len(res) < k:
                j = 0
                while len(buckets[i]) > 0 and j < len(buckets[i]) and len(res) < k:
                    res.append(buckets[i][j])
                    j += 1
        return res

        
        