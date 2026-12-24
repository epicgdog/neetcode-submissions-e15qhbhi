"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque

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
        q = deque()
        q.append(node)

        while q:
            curr_node = q.popleft()
            if curr_node not in d:
                d[curr_node] = Node(curr_node.val)

            for neighbor in curr_node.neighbors:
                if neighbor not in d:
                    # add to queue to be processed
                    d[neighbor] = Node(neighbor.val)
                    q.append(neighbor)
                d[curr_node].neighbors.append(d[neighbor])

        return d[node]

            





        