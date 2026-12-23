class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */

    // check if both strings are the same length, if not return false
    // sort both strings and compare the two, if equal return true, otherwise false
    isAnagram(s, t) {
        if(s.length !== t.length)return false

        if(s.split('').sort().join() === t.split('').sort().join()) return true

        return false
    }
}
