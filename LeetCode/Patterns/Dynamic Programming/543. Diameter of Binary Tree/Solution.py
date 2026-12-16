# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def diameterOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        a=[0]
        
        def height(root):
            if root is None:
                return 0
            l=height(root.left)
            r=height(root.right)
            a[0]=max(a[0],l+r)

            return 1 + max(l, r)

        height(root)
        return a[0]
