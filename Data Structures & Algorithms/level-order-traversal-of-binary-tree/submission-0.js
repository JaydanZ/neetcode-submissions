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
     * @return {number[][]}
     */
    levelOrder(root) {
        // use BFS
        // which will involve a queue
        if(!root) return []

        const queue = [{
            currentNode: root,
            nodeLevel: 1
        }]
        const nodeHashmap = new Map()

        while (queue.length > 0){
            let node = queue.shift()

            if(nodeHashmap.has(node.nodeLevel)){
                const storedNodes = nodeHashmap.get(node.nodeLevel)
                storedNodes.push(node.currentNode.val)
                nodeHashmap.set(node.nodeLevel, storedNodes)
            } else {
                const storedNodes = []
                storedNodes.push(node.currentNode.val)
                nodeHashmap.set(node.nodeLevel, storedNodes)
            }

            if(node.currentNode.left){
                const newNode = {
                    currentNode: node.currentNode.left,
                    nodeLevel: node.nodeLevel + 1
                }
                queue.push(newNode)
            }

            if(node.currentNode.right){
                const newNode = {
                    currentNode: node.currentNode.right,
                    nodeLevel: node.nodeLevel + 1
                }
                queue.push(newNode)
            }
        }

        return Array.from(nodeHashmap.values())
    }
}
