class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def print_tree(node, level=0, prefix="Root:"):
    if node is not None:
        print(" " * (level * 2) + prefix + str(node.value))
        if node.left:
            print_tree(node.left, level + 1, "L---")
        if node.right:
            print_tree(node.right, level + 1, "R---")

def add_node_by_path(root, path, value):
    current = root

    for direction in path[:-1]:
        if direction == "L":
            if current.left is None:
                current.left = Node(None)
            current = current.left
        elif direction == "R":
            if current.right is None:
                current.right = Node(None)
            current = current.right

    if path[-1] == "L":
        current.left = Node(value)
    elif path[-1] == "R":
        current.right = Node(value)


import yaml


def build_tree_from_yaml_file(filename):
    with open(filename, "r") as file:
        data = yaml.safe_load(file)
    return build_tree_from_dict(data)


def build_tree_from_dict(data):
    if data is None:
        return None

    node = Node(data.get("value"))
    node.left = build_tree_from_dict(data.get("left"))
    node.right = build_tree_from_dict(data.get("right"))
    return node

def tree_to_dict(node):
    if node is None:
        return None

    data = {"value": node.value}

    if node.left:
        data["left"] = tree_to_dict(node.left)
    if node.right:
        data["right"] = tree_to_dict(node.right)

    return data


def write_tree_to_yaml_file(root, filename):
    data = tree_to_dict(root)
    with open(filename, "w") as file:
        yaml.dump(data, file)

