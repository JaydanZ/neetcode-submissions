"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # Given a node in a connected undirected graph, return a deep copy of the graph
        # deep copy means starting and building a new graph with the same structure (same edges and vertexs) as the given input graph
        # The input node will always be the first node in the graph and have 1 as the value

        # observations
        # the first node will always be given 1 as the value
        # if node is None, we need to return None
        
        # approach
        # we will utilize a DFS
        # when we are building the new graph (deep copy), we need to ensure we are also remembering to build deep copies of each neighbor but not make duplicates
        # to avoid duplicates, we will utilize a hashmap (why a hashmap instead of a set?)
        # since we want to avoid creating duplicate deep copies, we are going to use a hashmap with the key being the original node
        # and when we are looping through the nodes neighbors, we will check if we've already created a deep copy of the node
        # if we have, just append it to the deep copy node's neighbors list
        # otherwise we need to create the neighbors deep copy and then store it in the hashmap
        # once we've created deep copies of every node and handled each nodes neighbors list, we need to return the first deep copy node we created

        if node is None:
            return None

        nodeToCopy = {}

        def copyNode(node):
            if node in nodeToCopy:
                return nodeToCopy[node]
            
            # since node does not exist in hashmap, we need to create it and store it
            deepCopy = Node(node.val)
            nodeToCopy[node] = deepCopy

            # now we need to loop through original node's neighbors list
            for neighborNode in node.neighbors:
                deepCopy.neighbors.append(copyNode(neighborNode))
            return deepCopy


        return copyNode(node)