# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # if not preorder and not inorder:
        #     return None

        # root = TreeNode(preorder[0])
        # mid = inorder.index(preorder[0])
        # root.left = self.buildTree(preorder[1:mid+1], inorder[:mid])
        # root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])

        # return root

        idx = {val: i for i, val in enumerate(inorder)}   # value -> position in inorder
        self.pre = 0                                      # next root to read from preorder

        def dfs(l, r):                    # build the tree for inorder[l..r]
            if l > r:                     # empty range, no node here
                return None

            root_val = preorder[self.pre] # next value in preorder is this subtree's root
            self.pre += 1                 # move the pointer for the next call
            root = TreeNode(root_val)

            mid = idx[root_val]           # where the root sits in inorder
            root.left = dfs(l, mid - 1)   # everything left of mid
            root.right = dfs(mid + 1, r)  # everything right of mid
            return root

        return dfs(0, len(inorder) - 1)   # start with the whole inorder list

        