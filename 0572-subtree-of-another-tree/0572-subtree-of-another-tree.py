# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:

    # Main function: checks whether subRoot exists inside root
    def isSubtree(self, root: Optional[TreeNode],
                  subRoot: Optional[TreeNode]) -> bool:

        # If subRoot is empty, it is a subtree
        if subRoot is None:
            return True

        # If root is empty but subRoot is not
        if root is None:
            return False

        # Check whether both trees are identical
        if self.isSameTree(root, subRoot):
            return True

        # Search in the left and right subtrees
        left_check = self.isSubtree(root.left, subRoot)
        right_check = self.isSubtree(root.right, subRoot)

        return left_check or right_check


    # Helper function: checks whether two trees are identical
    def isSameTree(self, p: Optional[TreeNode],
                   q: Optional[TreeNode]) -> bool:

        # Both nodes are empty
        if p is None and q is None:
            return True

        # One node is empty or values are different
        if p is None or q is None or p.val != q.val:
            return False

        # Compare left and right children
        left_compare = self.isSameTree(p.left, q.left)
        right_compare = self.isSameTree(p.right, q.right)

        return left_compare and right_compare