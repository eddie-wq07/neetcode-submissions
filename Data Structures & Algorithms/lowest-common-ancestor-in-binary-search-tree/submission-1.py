# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        queue = deque()
        
        queue.append(root)

        while queue: 
            for i in range(len(queue)): 
                curr = queue.popleft()

                if p.val < q.val: 
                    if (p.val <= curr.val <= q.val): 
                        return curr
                else: 
                    if (p.val >= curr.val >= q.val): 
                        return curr
                
                if curr.left: 
                    queue.append(curr.left)
                if curr.right: 
                    queue.append(curr.right)

                