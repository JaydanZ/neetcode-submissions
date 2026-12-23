class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number}
     */
    search(nums, target) {
        // since its o(logn) time, we need to utilize a binary search
        // two pointers, start and end
        // start will start at the beginning of nums
        // end starts at end of nums
        // we need to calculate m: m = start + ((end - start) / 2)
        // if m is less than target, update start to m + 1
        // if m is greater than target, update end to m - 1
        // if m equals target return index

        if(nums.length <= 1){
            if(nums[0] === target){
                return 0
            }
            return -1
        } 

        let start = 0;
        let end = nums.length - 1

        while(start <= end){
            let m = start + Math.floor((end - start) / 2)

            if(nums[m] < target){
                start = m + 1
            } else if(nums[m] > target){
                end = m - 1
            }

            if(nums[m] === target){
                return m
            }
        }

        return -1
    }
}
