class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */

    twoSum(nums, target) {
        const numsMap = new Map();
        const result = []

        for (let i = 0; i< nums.length; i++){
            numsMap.set(nums[i],i)
        }

        for (let j = 0; j < nums.length; j++){
            let targetVal = target - nums[j]
            let numInMap = numsMap.get(targetVal)

            if(numInMap && numInMap != j){
                result.push(numInMap)
                result.push(j)
                break;
            }
        }

        return result
    }
}
