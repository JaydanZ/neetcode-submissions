# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # given the root of a binary tree, return the number of good nodes within the tree
        # a good node is a node that has a path between it and the root node with no nodes in that path greater than the good node

        # observations
        # visual rep of good node: 1 -> 5 -> 4 (the good node in this case would be 5 since 4 is less than 5)
        # number of nodes in the tree can be between 1 and 100,000
        # if there is only one node, return 1 since the root can be a good node
        # the val of a node can be between -100 and 100
        # we need to somehow keep track of all the nodes we've seen in the path to x node
        # we can actually just keep track of the max val we've seen in the current path and just compare the x node's value to it

        # time: o(n)
        # space: o(n)

        goodNodeCount = 0
        maxVal = root.val

        def determineGoodNode(node, maxVal):
            nonlocal goodNodeCount
            if not node:
                return
            if node.val >= maxVal:
                goodNodeCount += 1

            maxVal = max(maxVal, node.val)

            determineGoodNode(node.left,maxVal)
            determineGoodNode(node.right, maxVal)

        determineGoodNode(root, maxVal)
        return goodNodeCount