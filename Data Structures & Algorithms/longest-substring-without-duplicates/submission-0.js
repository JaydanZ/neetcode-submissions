class Solution {
    /**
     * @param {string} s
     * @return {number}
     */
    lengthOfLongestSubstring(s) {
        let longestS = 0;
        let subStringSet = new Set();
        let l = 0;

        for(let r = 0; r < s.length; r++){
            while(subStringSet.has(s[r])){
                subStringSet.delete(s[l]);
                l++;
            }

            let w = (r-l) + 1;
            longestS = Math.max(longestS,w);
            subStringSet.add(s[r]);
        }
        return longestS;
    }
}
