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
        d = {}
        def dfs(curr_node):
            if not curr_node:
                return

            d[curr_node.val] = Node(curr_node.val, [])

            new_neighbors = []
            for neighbor in curr_node.neighbors:
                if neighbor.val in d:
                    new_neighbors.append(d[neighbor.val])
                else:
                    new_neighbors.append(dfs(neighbor))
            d[curr_node.val].neighbors = new_neighbors

            return d[curr_node.val]


        return dfs(node)
            





        