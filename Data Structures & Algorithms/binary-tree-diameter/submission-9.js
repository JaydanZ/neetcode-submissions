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
    diameterOfBinaryTree(root) {
        if(!root) return 0

        const diameter = [0]

        this.maxHeight(root, diameter)

        return diameter[0]
    }

    maxHeight(root, diameter){
        if(!root) return 0

        const left = this.maxHeight(root.left, diameter)
        const right = this.maxHeight(root.right, diameter)

        diameter[0] = Math.max(diameter[0], left + right)

        return 1 + Math.max(left,right)
    }
}
