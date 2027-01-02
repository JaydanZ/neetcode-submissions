# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # given the roots of two binary trees, return true if there is a subtree of root with the same struct and node values
        # otherwise return false

        # observation
        # we need to check in our main tree if the sub tree exists
        # same as checking if two trees are equivalent once we have found the subtree

        # approach
        # traverse through the main tree
        # once we have found the root of the subtree in the main tree, recurse with another helper func
        # that will recurse through both trees and check if they are equal
        # otherwise return False

        def DFSCompare(mainTree, subTree):
            if not mainTree and not subTree:
                return True

            if mainTree and subTree and mainTree.val == subTree.val:
                return DFSCompare(mainTree.left, subTree.left) and DFSCompare(mainTree.right, subTree.right)

            return False
        
        def DFSMainTree(mainTree):
            if not mainTree:
                return False

            if mainTree and mainTree.val == subRoot.val:
                # we have found subroot
                # check if subTree is of size 1
                if DFSCompare(mainTree, subRoot):
                    return True

            return DFSMainTree(mainTree.left) or DFSMainTree(mainTree.right)


        return DFSMainTree(root)

        # time: o(n)
        # space: o(n)