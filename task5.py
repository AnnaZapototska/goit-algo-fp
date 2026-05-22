import uuid
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):

    if node is not None:

        graph.add_node(
            node.id,
            color=node.color,
            label=node.val
        )

        if node.left:

            graph.add_edge(node.id, node.left.id)

            l = x - 1 / 2 ** layer

            pos[node.left.id] = (l, y - 1)

            add_edges(
                graph,
                node.left,
                pos,
                x=l,
                y=y - 1,
                layer=layer + 1
            )

        if node.right:

            graph.add_edge(node.id, node.right.id)

            r = x + 1 / 2 ** layer

            pos[node.right.id] = (r, y - 1)

            add_edges(
                graph,
                node.right,
                pos,
                x=r,
                y=y - 1,
                layer=layer + 1
            )

    return graph


def draw_tree(tree_root, title="Tree"):

    tree = nx.DiGraph()

    pos = {tree_root.id: (0, 0)}

    tree = add_edges(tree, tree_root, pos)

    colors = [
        node[1]['color']
        for node in tree.nodes(data=True)
    ]

    labels = {
        node[0]: node[1]['label']
        for node in tree.nodes(data=True)
    }

    plt.figure(figsize=(8, 5))

    plt.title(title)

    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors
    )

    plt.show()


# Rainbow
def generate_color(step, total_steps):

    ratio = step / total_steps

    r = int(20 + 100 * ratio)
    g = int(80 + 175 * ratio)
    b = int(40 + 120 * ratio)

    return f'#{r:02X}{g:02X}{b:02X}'


# DFS — обхід у глибину
# Stack

def dfs_visualize(root):

    stack = [root]

    visited = set()

    order = []

    while stack:

        node = stack.pop()

        if node and node.id not in visited:

            visited.add(node.id)

            order.append(node)

            # right додаємо першим,
            # щоб left обходився першим
            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

    total = len(order)

    for i, node in enumerate(order):

        node.color = generate_color(i, total)

    draw_tree(root, title="DFS Traversal")


# BFS — обхід у ширину
# Queue

def bfs_visualize(root):

    queue = deque([root])

    visited = set()

    order = []

    while queue:

        node = queue.popleft()

        if node and node.id not in visited:

            visited.add(node.id)

            order.append(node)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

    total = len(order)

    for i, node in enumerate(order):

        node.color = generate_color(i, total)

    draw_tree(root, title="BFS Traversal")


# Створення дерева
root = Node(0)

root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)

root.right = Node(1)
root.right.left = Node(3)

# DFS
dfs_visualize(root)

# BFS
bfs_visualize(root)