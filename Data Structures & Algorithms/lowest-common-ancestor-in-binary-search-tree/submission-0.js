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
     * @param {TreeNode} p
     * @param {TreeNode} q
     * @return {TreeNode}
     */
    lowestCommonAncestor(root, p, q) {
        // BST
        // All nodes to left are lower than root
        // All nodes to right are higher than root
        // This rule applies to all subtress in the BST

        let currentNode = root

        while(currentNode){
            if(p.val > currentNode.val && q.val > currentNode.val){
                currentNode = currentNode.right
            } else if(p.val < currentNode.val && q.val < currentNode.val){
                currentNode = currentNode.left
            } else {
                return currentNode
            }
        }
        return null
    }
}
