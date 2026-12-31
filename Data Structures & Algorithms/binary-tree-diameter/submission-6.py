# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxLength = 0
        
        def dfs(node):
            nonlocal maxLength

            if not node:
                return 0

            leftHeight = dfs(node.left)
            rightHeight = dfs(node.right)
            pathLength = leftHeight + rightHeight

            maxLength = max(maxLength, pathLength)

            return 1 + max(leftHeight, rightHeight)

        dfs(root)

        return maxLength
