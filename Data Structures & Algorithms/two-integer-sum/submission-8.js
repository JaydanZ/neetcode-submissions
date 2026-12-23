class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */

    twoSum(nums, target) {
        const numsMap = new Map();

        for (let j = 0; j < nums.length; j++){
            let targetVal = target - nums[j]

            if(numsMap.has(targetVal)){
                return [j, numsMap.get(targetVal)]
            }

            numsMap.set(nums[j],j)
        }
    }
}
