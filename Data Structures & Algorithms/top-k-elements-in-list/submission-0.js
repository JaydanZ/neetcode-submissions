class Solution {
    /**
     * @param {number[]} nums
     * @param {number} k
     * @return {number[]}
     */
    topKFrequent(nums, k) {
        const frequency = new Map();
        const result = []

        for (let i = 0; i < nums.length; i++){
            let currentVal = frequency.get(nums[i])
            if(currentVal){
                frequency.set(nums[i],currentVal + 1)
            } else {
                frequency.set(nums[i], 1)
            }
        }

        if(frequency.size !== 0){
            const sortedArray = [...frequency].sort((a,b) => b[1] - a[1])

            for (let j = 0; j < k; j++){
                result.push(sortedArray[j][0])
            }
        }
        return result
    }
}
