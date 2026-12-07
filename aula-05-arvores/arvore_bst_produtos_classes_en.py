class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if not self.root:
            self.root = Node(key)
        else:
            self._insert(self.root, key)

    def _insert(self, node, key):
        if key < node.key:
            if node.left:
                self._insert(node.left, key)
            else:
                node.left = Node(key)
        else:
            if node.right:
                self._insert(node.right, key)
            else:
                node.right = Node(key)

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if not node:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.key, end=' ')
            self.inorder(node.right)

produtos_bst = BST()
for p in ["Arroz", "Feijão", "Macarrão", "Leite", "Açúcar", "Café"]:
    produtos_bst.insert(p)


print(produtos_bst.search("Leite"))  
print(produtos_bst.search("Pão"))    

# Mostrar árvore em ordem
print("Produtos em ordem (BST): ", end='')
produtos_bst.inorder(produtos_bst.root)
