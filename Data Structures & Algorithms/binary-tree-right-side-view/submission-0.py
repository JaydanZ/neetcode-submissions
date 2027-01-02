from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # given root of binary tree, return only the nodes that are visible from the rightside of the tree
        
        # observations 
        # return output must be an array of nodes
        # the nodes must be in order from top to bottom in the return output
        # since we always want the node that can be visible from the right side on each level
        # points to a BFS approach with a queue
        # number of nodes in tree can be from 0 to 100
        # node value can be between -100 and 100
        
        # approach
        # we will traverse the tree with BFS
        # we need to determine what level we are at so inside the while loop (while q)
        # for each while iteration, capture the length of the queue
        # this will tell us how many nodes are at the current level
        # then we will run a for loop, popping the nodes in the queue and then storing their children
        # when we get to the last node for the level, store it in a temp variable
        # then outside the for loop, push that variable storing the last node into the result array
        # since the last node will always be the right most node
        # time: o(n)
        # space: o(n + m)

        q = deque()
        res = []

        if not root:
            return res

        q.append(root)

        while q:
            n = len(q)
            lastNode = None
            for _ in range(n):
                curNode = q.popleft()
                lastNode = curNode
                if curNode.left: q.append(curNode.left)
                if curNode.right: q.append(curNode.right)
            if lastNode:
                res.append(lastNode.val)
        
        return res