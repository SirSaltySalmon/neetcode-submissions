from collections import deque, defaultdict
class Solution:
    def canFinish(self, numCourses, prerequisites):
        # 1. Build in_degree count and adjacency list
        in_degree = [0] * numCourses
        graph = defaultdict(list)
        
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course] += 1
            graph[prereq]
        
        # 2. Queue all courses with in_degree 0
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)
        
        # 3. BFS: process and reduce in_degrees
        processed_count = 0
        while queue:
            cur = queue.popleft()
            processed_count += 1
            for nextCourse in graph[cur]:
                in_degree[nextCourse] -= 1
                if in_degree[nextCourse] == 0:
                    queue.append(nextCourse)
        
        # 4. Check if all courses were processed
        return processed_count == numCourses