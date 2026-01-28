from tree import build_tree_from_yaml_file, print_tree, write_tree_to_yaml_file

root = build_tree_from_yaml_file("test.yaml")
print_tree(root)

write_tree_to_yaml_file(root, "output.yaml")
print("\nTree written to output.yaml")




