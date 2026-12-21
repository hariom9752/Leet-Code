class Solution:
    def preorderTraversal(self, root):
        res = []
        cur = root

        while cur:
            if not cur.left:
                res.append(cur.val)
                cur = cur.right
            else:
                pred = cur.left
                while pred.right and pred.right is not cur:
                    pred = pred.right

                if not pred.right:
                    res.append(cur.val)   # visit before going left
                    pred.right = cur      # create thread
                    cur = cur.left
                else:
                    pred.right = None     # remove thread
                    cur = cur.right

        return res