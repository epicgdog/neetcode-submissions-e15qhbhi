class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # tree: no cycles, can have multiple parents
        # literally just detect some cycles
        # also make sure its fully connected
        # any 2 nodes have same path should be the same as no cycles

        d = {}
        for i in range(n):
            d[i] = []
        for edge in edges:
            parent = edge[0]
            child = edge[1]
            d[parent].append(child)
            d[child].append(parent)

        visited = set()
        def dfs(curr, parent):
            if curr in visited: 
                return False
            
            visited.add(curr)
            for neighbor in d[curr]:
                if neighbor == parent:
                    continue
                if not dfs(neighbor, curr):
                    return False
            
            return True


        return dfs(0, -1) and len(visited) == n


        

        