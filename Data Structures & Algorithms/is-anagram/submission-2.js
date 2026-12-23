class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        // check if strings are anagrams
        // current idea: use a map to store how many times a char appears in a string
        // a map for each string
        // compare both maps, if they don't have the same chars or they have different char counts
        // return false, otherwise return true

        // in loop
        // check if char in string exists in map
        // if yes, increase count
        // if no, add to map

        // in 2nd loop, for each with one map
        // check if current char from map exists in other map,
        // if yes, check if counts from both maps equal each other
        // if not in either case return false
        // otherwise return true

        let isAnagram = false;
        const sMap = new Map()
        const tMap = new Map()

        if(s.length !== t.length) return false

        for(let i = 0; i<s.length; i++){
            if(sMap.has(s[i])){
                sMap.set(s[i],sMap.get(s[i]) + 1)
            } else {
                sMap.set(s[i], 1)
            }

            if(tMap.has(t[i])){
                tMap.set(t[i],tMap.get(t[i]) + 1)
            } else {
                tMap.set(t[i], 1)
            }
        }

        for(const [key,value] of sMap){
            if(!tMap.has(key)) return false

            if(tMap.get(key) === value){
                isAnagram = true
            } else {
                return false
            }
        }

        return isAnagram
    }
}
