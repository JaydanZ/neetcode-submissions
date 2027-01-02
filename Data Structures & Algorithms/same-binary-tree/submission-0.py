# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # given two binary trees p and q, return true if they are equivalent
        # otherwise return false

        # observations
        # what determines a equivalent binary tree?
        # has to be the same structrue and layout
        # each left and right child in every subtree in both trees must be the same values
        # if they are an different value or that child does not exist, they are not equivalent

        # approach
        # we can use DFS to traverse both trees at the same time
        # and when we are traversing just check if the current subtree we are at is equivalent and the pass up the boolean when we are returning

        def DFS(firstTree, secondTree):
            if not firstTree and not secondTree:
                # we are at leaf nodes
                return True

            if firstTree and secondTree and firstTree.val == secondTree.val:
                return DFS(firstTree.left,secondTree.left) and DFS(firstTree.right, secondTree.right)

            return False
            
        return DFS(p,q)