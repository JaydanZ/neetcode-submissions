class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {

        // return arrays of matching anagrams, they dont need to be sorted
        // check if current string has any matching anagrams in the array
        // if yes, move those strings into it's own array
        // if the string has no anagrams, move it into it's own array
        // we can make the result array while we are looping through the main strs array
        // during loop, we need a way to skip a str that has already been added into a subArray

        const anagrams = new Map()

        // calculate key then add str to map
        for(let i = 0; i < strs.length; i++){
            const count = new Array(26).fill(0)
            for (let c of strs[i]){
                count[c.charCodeAt(0) - 'a'.charCodeAt(0)] += 1;
            }

            const key = count.join(',')

            if(anagrams.has(key)){
                anagrams.set(key, [...anagrams.get(key),strs[i]])
            } else {
                anagrams.set(key, [strs[i]])
            }
        }

        return Array.from(anagrams.values())
    }
}
