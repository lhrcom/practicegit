from collections import deque

class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left: TreeNode | None = None
        self.right: TreeNode | None = None


n1 = TreeNode(val=1)
n2 = TreeNode(val=2)
n3 = TreeNode(val=3)
n4 = TreeNode(val=4)
n5 = TreeNode(val=5)

n1.left = n2
n1.right = n3
n2.left = n4
n2.right = n5


def bfs(root):
    queue = deque([root])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node.val)

        for neighbor in [node.left, node.right]:
            if neighbor is not None:
                queue.append(neighbor)

    return order

print(bfs(n1))

