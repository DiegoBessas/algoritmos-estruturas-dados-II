class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    cur = root
    while True:
        if value < cur.val:
            if cur.left is None:
                cur.left = Node(value)
                break
            cur = cur.left
        else:
            if cur.right is None:
                cur.right = Node(value)
                break
            cur = cur.right
    return root

def build_tree(values):
    root = None
    for v in values:
        root = insert(root, v)
    return root

def preorder_collect(node, out=None):
    if out is None:
        out = []
    if node:
        out.append(node.val)
        preorder_collect(node.left, out)
        preorder_collect(node.right, out)
    return out

def combine_trees(raiz_a, seq_b):
    if not seq_b:
        return raiz_a
    root = Node(seq_b[0])
    if raiz_a:
        for v in preorder_collect(raiz_a):
            insert(root, v)
    for v in seq_b[1:]:
        insert(root, v)
    return root

def print_tree(node, level=0):
    if not node:
        return
    prefix = "Raiz: " if level == 0 else "    " * (level - 1) + "|-"
    print(prefix + str(node.val))
    print_tree(node.left, level + 1)
    print_tree(node.right, level + 1)

def parse_ints(s):
    s = s.strip()
    if not s:
        return []
    return list(map(int, s.split()))

def main():
    try:
        a = parse_ints(input("Digite os valores da primeira sequência separados por espaços: "))
    except ValueError:
        print("Entrada inválida. Use números inteiros.")
        return
    raiz = build_tree(a)

    try:
        b = parse_ints(input("Digite os valores da segunda sequência separados por espaços: "))
    except ValueError:
        print("Entrada inválida. Use números inteiros.")
        return

    raiz_combinada = combine_trees(raiz, b)
    print("\nÁrvore combinada:")
    print_tree(raiz_combinada)

if __name__ == "__main__":
    main()