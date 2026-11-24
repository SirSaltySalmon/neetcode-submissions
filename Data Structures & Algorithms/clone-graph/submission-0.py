"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        cloned_dict = {}
        
        def clone(node: Optional['Node']) -> Optional['Node']:
            if node is None:
                return None
            if node in cloned_dict:
                return cloned_dict[node]
            
            node_copy = Node(node.val)
            cloned_dict[node] = node_copy

            for n in node.neighbors:
                node_copy.neighbors.append(clone(n))
            
            return node_copy
        
        return clone(node)