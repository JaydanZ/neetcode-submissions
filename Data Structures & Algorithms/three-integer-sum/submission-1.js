class Solution {
    /**
     * @param {number[]} nums
     * @return {number[][]}
     */

    // Each indice must be unique
    // We should sort nums array (helps with getting rid of duplicates)
    // Then we will loop through sorted array
    // In the case we found a combination, we must always remember the first value we use (to ensure we don't have duplicate combs)
    // When looping, we will use 2 pointer approach
    // If the total value is greater than 0, decrement R ptr, if less than, increment L ptr

    threeSum(nums) {
        const sortedNums = nums.sort((a,b) => a - b);
        let result = []

        for(let i = 0; i<sortedNums.length; i++){
            if(sortedNums[i] > 0) break;
            if(i > 0 && sortedNums[i] === sortedNums[i - 1]) continue;

            let l = i + 1;
            let r = sortedNums.length - 1;

                while(l < r){
                    let sum = sortedNums[i] + sortedNums[l] + sortedNums[r];

                    if(sum > 0) r--;

                    if(sum < 0) l++;

                    if(sum === 0){
                        result.push([sortedNums[i],sortedNums[l],sortedNums[r]])
                        l++;
                        r--;
                        while (l < r && sortedNums[l] === sortedNums[l - 1]) {
                            l++;
                        }
                    }
                }
        }

        return result;
    }
}
