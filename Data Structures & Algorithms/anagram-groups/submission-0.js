class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */

    // Each matching anagram must be in there respective sub arrays

    // Loop through strs array 
    // Check in result array if string at I is a matching anagram to an existing sub array
    // If not, create new sub array and push into result array
    // If yes, push into respective sub array

    groupAnagrams(strs) {
        const result = []

        for(let i = 0; i<strs.length; i++){
            let found = false;
            for(let j = 0; j<result.length; j++){

                    if(strs[i].split('').sort().join() === result[j][0].split('').sort().join()){
                        result[j].push(strs[i]);
                        found = true;
                        break;
                    }

            }

            if(!found) result.push([strs[i]]);
        }

        return result;
    }
}
