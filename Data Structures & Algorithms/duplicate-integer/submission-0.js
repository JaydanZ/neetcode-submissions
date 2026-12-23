class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */

    // create a found array
    // Then loop through the nums array
    // Check if the number at I is in the found array
    // If yes then return true. If no, store num in array


    hasDuplicate(nums) {
        const found = new Set();
        for(const num of nums){
            if(found.has(num)) return true
            found.add(num)
        }
        return false;
    }
}
