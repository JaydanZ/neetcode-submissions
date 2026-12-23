class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */

    // We need to use a stack
    // If its an open braket, we can just push it on the stack
    // If its a close bracket, check if prev item on stack equals the matching open bracket of the current bracket 
    // If first bracket is close, return false since can't start with a close bracket
    // We can use a map to store the matching brackets
    isValid(s) {
        const closedToOpen = new Map([[")","("],["}","{"],["]","["]])
        let stack = [];

        for (let i = 0; i < s.length; i++){
            if(closedToOpen.has(s[i])){
                if(stack.length > 0 && stack[stack.length - 1] === closedToOpen.get(s[i])){
                    stack.pop()
                } else {
                    return false;
                }
            } else {
                stack.push(s[i]);
            }
        }

        return stack.length === 0
    }
}
