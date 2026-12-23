class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number}
     */
    search(nums, target) {
        // since we need a solution in O(logN) time, we need to utilize binary search
        // 2 pointers, Left and Right
        // Left starts at 0 and Right starts at nums.length - 1
        // Run the calculation in a while loop, it runs while L <= R
        // The calculation we are running: Finding the middle index between L and R
        // We calculate that by this expression: M = L + ((R-L) // 2)
        // We first need to check if M is equal to the target, if yes return the index
        // If M is less than the target, means the target might exist on the left side, adjust R to M - 1
        // If M is greater than the target, means the target might exist on the right side, adjust L to M + 1
        // If the while loop condition fails, return -1

        let L = 0;
        let R = nums.length - 1

        while(L <= R){
            const M = Math.floor(L + ((R-L) / 2))

            if(nums[M] === target){
                return M
            } else if(nums[M] < target){
                L = M + 1
            } else {
                R = M - 1
            }
        }

        return -1
    }
}
