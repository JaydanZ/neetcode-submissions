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
     * @return {TreeNode}
     */
    invertTree(root) {
        if(!root) return null

        let left = root.left
        let right = root.right

        root.right = left
        root.left = right

        this.invertTree(root.right)
        this.invertTree(root.left)

        return root
    }
}
