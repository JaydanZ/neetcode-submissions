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

        const isBalanced = [0]

        this.maxHeight(root, isBalanced)

        return isBalanced[0]
    }

    maxHeight(root, isBalanced){
        if(!root) return [1, 0]

        let leftHeight = this.maxHeight(root.left, isBalanced)
        let rightHeight = this.maxHeight(root.right, isBalanced)

        const balanced = 
            leftHeight[0] === 1 &&
            rightHeight[0] === 1 &&
            Math.abs(leftHeight[1] - rightHeight[1]) <= 1;

        if(balanced){
            isBalanced[0] = true
        } else {
            isBalanced[0] = false
        }

        const height = 1 + Math.max(leftHeight[1], rightHeight[1])

        return [balanced ? 1 : 0, height]
        
    }
}
