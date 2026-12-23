class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    productExceptSelf(nums) {
        let output = new Array(nums.length)
        let prefix = 1
        let postfix = 1

        // prefix
        for (let i = 0; i < nums.length; i++){
            output[i] = prefix
            prefix = prefix * nums[i]
        }

        // postfix
        for (let i = nums.length - 1; i >= 0; i--){
            output[i] = output[i] * postfix
            postfix = postfix * nums[i]
        }
        return output
    }
}
