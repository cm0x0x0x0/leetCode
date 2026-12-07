class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        table = dict()
        taken = [0] * (numCourses+1) # 0: not visited, 1: processing, 2: visited
        st = []

        for a, b in prerequisites:
            if a not in table:
                table[a] = []
            
            table[a].append(b)
        

        def dfs(course):
            if taken[course] == 1:
                return False
            
            if taken[course] == 2:
                return True
            
            taken[course] = 1

            if course not in table:
                taken[course] = 2
                return True
                
            for pre in table[course]:
                if not dfs(pre):
                    return False
            
            taken[course] = 2
            return True
        

        for course in range(numCourses):
           if not dfs(course):
            return False

        return True
        

        
