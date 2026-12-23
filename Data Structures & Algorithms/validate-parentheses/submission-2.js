class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s) {
        // approach: we are going to use a stack
        // looping through string
        // if we come across a open bracket, add to the stack
        // if we come across a closing bracket that directly matches the opening bracket, then we pop opening bracket off of stack
        // if we come across a closing bracket that doesn't match the opening bracket at the end of the stack, string is invalid

        const matchingBrackets = {
            "{": "}",
            "(": ")",
            "[": "]"
        }

        let stack = []

        for(let i = 0; i<s.length; i++){
            if(s[i] === "{" || s[i] === "(" || s[i] === "["){
                stack.push(s[i])
            } else {
                let end = stack.length - 1
                if(matchingBrackets[stack[end]] === s[i]){
                    stack.pop()
                } else {
                    return false
                }
            }
        }

        if(stack.length > 0) return false
        return true
    }
}
