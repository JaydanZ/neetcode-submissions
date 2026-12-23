/**
 * Definition for a binary tree node.
 * class TreeNode {
 *     constructor(val = 0, left = null, right = null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    /**
     * @param {TreeNode} root
     * @return {number}
     */
    maxDepth(root) {
        // Iterative approach
        let stack = [[root,1]]
        let max = 0;

        while(stack.length > 0){
            let currentPop = stack.pop()
            let node = currentPop[0]
            let depth = currentPop[1]

            if(node !== null){
                max = Math.max(max, depth)
                stack.push([node.left, depth + 1])
                stack.push([node.right, depth + 1])
            }
        }

        return max
    }
}
