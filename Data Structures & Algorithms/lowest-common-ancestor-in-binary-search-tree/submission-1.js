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
        // all nodes are unique
        // bst
        // left child will always be smaller than node
        // right child will always be greater than node

        // if root is less than p and q, we go right
        // if root is greater than p and q, we go left
        // if root either equals p or q, that means either p or q (which ever one is equal) is the LCA since the ancestor is allowed to be a descendant of itself
        // if root is less than either p or q and greater than p or q, that means we've found a split and our current node is the LCA

        // DFS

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
