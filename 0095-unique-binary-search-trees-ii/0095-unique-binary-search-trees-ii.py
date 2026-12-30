class Solution(object):
    def generateTrees(self, n):
        def build(left, right):
            if left > right:
                return [None]

            res = []
            for val in range(left, right + 1):
                for left_tree in build(left, val - 1):
                    for right_tree in build(val + 1, right):
                        res.append(TreeNode(val, left_tree, right_tree))
            return res

        return build(1, n)
