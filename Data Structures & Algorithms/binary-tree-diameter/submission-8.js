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

        const d = [0]
        this.maxHeight(root, d)

        return d[0]
    }

    maxHeight(root, d){
        if(!root) return 0

        let left = this.maxHeight(root.left, d)
        let right = this.maxHeight(root.right, d)

        d[0] = Math.max(d[0], left + right)
        return 1 + Math.max(left,right)
    }
}
