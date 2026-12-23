class Solution {
    /**
     * @param {string} s
     * @param {number} k
     * @return {number}
     */

    // Looking for longest substring of repeating characters ex: (x,x,x,x,x....)
    // Two ptr approach, sliding window
    // Formula we can use: Length of window (R-L + 1) - MaxF(number of occurences from highest occurenced char)
    // ^ check with result of above against K, if less than or equal, then our window is valid and we can increment R ptr
    // If greater, then loop, increment L ptr until formula above results in a value less than or equal to k
    // Only need to calculate if the current char has a higher MaxF than our current MaxF
    // Longest substring is length of window (R-L + 1)
    characterReplacement(s, k) {
        const map = new Map();
        let result = 0;
        let l = 0;
        let maxF = 0;

        for(let r = 0; r<s.length; r++){
            map.set(s[r],(map.get(s[r]) || 0) + 1)
            maxF = Math.max(maxF,map.get(s[r]))

            while((r-l + 1) - maxF > k){
                map.set(s[l],map.get(s[l]) - 1)
                l++;
            }

            result = Math.max(result,r-l + 1)
        }

        return result;
    }
}
