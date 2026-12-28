class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # traverse from the first one and then keep track of what was visited. 
        # skip to next node that isn't visited and traverse. 
        # repeat until all nodes have been visited

        d = [[] for _ in range(n)]

        for edge in edges:
            n1 = edge[0]
            n2 = edge[1]
            d[n1].append(n2)
            d[n2].append(n1)

        visited = set()
        visiting = set()

        def dfs(curr):
            if curr in visited or curr in visiting:
                return
            
            visiting.add(curr)
            for neighbor in d[curr]:
                dfs(neighbor)
            
            visiting.remove(curr)
            visited.add(curr)


        i = 0
        total = 0
        while i < n:
            dfs(i)
            while i in visited:
                i += 1
            total += 1

        return total
            
