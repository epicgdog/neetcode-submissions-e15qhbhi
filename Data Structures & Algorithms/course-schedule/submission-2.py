class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # prerequisites are basically a DAG
        # how do i build a prereq tree based on this?
        # relationships should only move in one direction
        # loop through prereqs and decide if each pair is valid or not
        # just a cycle detection problem, but only given the edges
        # the order of the pairs doesn't really matter, can sort by the first item
        # then we can actually declare that the second item cannot be smaller? 
        # or just store which values map to a prereq
        # you still can just sort it first, but im wondering if you don't even needf to sort and you can just loop through each pair and build from there. 
        

        # lets first build a prereq hashmap to make it easier to do 

        d = {}

        def dfs(course, visiting, visited):
            if not course in d or course in visited:
                return 

            if course in visiting:
                return True


            visiting.add(course)
            neighbors = d[course]
            for neighbor in neighbors:
                if dfs(neighbor, visiting, visited): 
                    return True

            visiting.remove(course)
            visited.add(course)

        for pair in prerequisites:
            start = pair[0]
            end = pair[1]
            if start not in d:
                d[start] = []
            d[start].append(end)


        visited = set()
        visiting = set()
        for course in range(numCourses):
            if dfs(course, visiting, visited):
                # loop, means there isn't a valid thing
                return False

        return True