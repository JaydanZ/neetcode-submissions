class Solution {
    /**
     * @param {string} s
     * @return {number}
     */
    lengthOfLongestSubstring(s) {
        // find the length of the longest substring without duplicate characters
        // can be any printable ascii char

        // current solution:
        // create a set, add the chars in and the moment a duplicate is found, we adjust the sliding window (l, r)
        // length of the string can be 0 or 1 (keep in mind)
        // adjusting algo:
        // left will start at index 0, right will start at r + 1 (after checking if length of string is 0 or 1)
        // if left doesn't equal right, advance right pointer
        // if they do equal, advance both pointers
        // if a duplicate is found in set, advance left ptr, remove char from set
        // if duplicate is not found, add char to set
        
        const subStringSet = new Set()
        let l = 0;
        let res = 0;

        for(let r = 0; r < s.length; r++){
            while(subStringSet.has(s[r])){
                subStringSet.delete(s[l])
                l++
            }
            subStringSet.add(s[r])
            res = Math.max(res, r - l + 1)
        }

        return res

    }
}
