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
     * @return {boolean}
     */
    isBalanced(root) {
        if(!root) return true

        // DFS
        // recursion
        const isBalancedTree = [false]
        this.dfs(root, isBalancedTree)
        return isBalancedTree[0]

    }

    dfs(root, isBalancedTree){
        if(!root) return [1, 0]

        const left = this.dfs(root.left, isBalancedTree)
        const right = this.dfs(root.right, isBalancedTree)

        const balanced = 
            left[0] === 1 &&
            right[0] === 1 &&
            Math.abs(left[1] - right[1]) <= 1

        const height = 1 + Math.max(left[1], right[1])

        if(balanced){
            isBalancedTree[0] = true
        } else {
            isBalancedTree[0] = false
        }

        return [balanced ? 1 : 0, height]
    }
}
