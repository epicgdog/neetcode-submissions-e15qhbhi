"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # given adjacency, know the values and the neighbors
        # loop through each node and create a node for each one. 
        # node is a Node, not an adjacency list. 
        # dfs, if node in d then we know its already created. just mkae sure it has the connection. 
        # dfs should return a new node

        if not node:
            return None

        d = {}
        def dfs(curr_node):
            if curr_node in d:
                return d[curr_node]

            copy = Node(curr_node.val)
            d[curr_node] = copy

            for neighbor in curr_node.neighbors:
                copy.neighbors.append(dfs(neighbor))

            return copy


        return dfs(node)
            





        