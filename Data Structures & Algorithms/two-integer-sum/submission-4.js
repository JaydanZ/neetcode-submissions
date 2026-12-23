class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */

    // Use a hashmap
    // we can know which numbers we will need to add up to target by calculating the difference (target - i)
    // After calc, if the difference isn't in hashmap, then add current value along with its index into hashmap (value = key, indice = value stored)

    twoSum(nums, target) {
        const map = new Map()

        for (let i = 0; i<nums.length; i++){
            const diff = target - nums[i];

            if(map.has(diff)) return [map.get(diff),i]

            map.set(nums[i],i)
        }

        return [];
    }
}
