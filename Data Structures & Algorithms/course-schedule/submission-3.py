from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # this sounds like building a dep graph
        # then see if we spot a cycle
        # to spot a cycle, bfs, and if in visit,
        # kill.
        # can we use slow and fast pointer?
        # its not sequenceable so i dont think
        # theres just gonna be pairs way far from
        # anyone else

        adjMap = defaultdict(list)
        for prereq in prerequisites:
            adjMap[prereq[0]].append(prereq[1])
            adjMap[prereq[1]]
        
        visit = set()

        for course in list(adjMap.keys()):
            if course in visit:
                continue
            visiting = set()
            visiting.add(course)

            def explore(deps):
                for dep in deps:
                    if dep in visit:
                        continue
                    if dep in visiting:
                        return False
                    visiting.add(dep)
                    if not explore(adjMap[dep]):
                        return False
                    visiting.remove(dep)
                    visit.add(dep)
                return True
            
            if not explore(adjMap[course]):
                return False
            
            visit.add(course)
        
        return True