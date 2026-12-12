class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        table = dict()
        visited = [0] * numCourses
        result = []

        for a, b in prerequisites:
            if a not in table:
                table[a] = [b]
            else:
                table[a].append(b)

        def dfs(i):
            # 1. 이미 방문 완료한 노드라면?
            if visited[i] == 2:
                return True

            # 2. 현재 탐색 중인 노드라면?
            # 사이클이 발생했다는 의미입니다.
            if visited[i] == 1:
                return False

            # 3. 현재 노드를 탐색 중으로 변경
            visited[i] = 1

            # 4. 선수 과목들을 DFS로 탐색
            for pre in table.get(i, []):
                if not dfs(pre):
                    return False

            # 5. 탐색 완료 처리 및 결과 추가
            visited[i] = 2
            result.append(i)

            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return result