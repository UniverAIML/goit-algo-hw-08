
class Node:
    """Клас для представлення вузла двійкового дерева пошуку"""
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.val) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


class AVLNode:
    """Клас для представлення вузла AVL-дерева"""
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        ret = "\t" * level + prefix + str(self.key) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret


def find_min_in_bst(root):
    """
    Знаходить найменше значення в двійковому дереві пошуку.
    """
    if root is None:
        return None
    
    # Йдемо ліворуч, поки не знайдемо найлівіший вузол
    current = root
    while current.left is not None:
        current = current.left
    
    return current.val


def find_min_in_avl(root):
    """
    Знаходить найменше значення в AVL-дереві.
    """
    if root is None:
        return None
    
    # Йдемо ліворуч, поки не знайдемо найлівіший вузол
    current = root
    while current.left is not None:
        current = current.left
    
    return current.key

# Функції для створення дерев (з лекції)
def insert_bst(root, key):
    """Вставка в BST"""
    if root is None:
        return Node(key)
    else:
        if key < root.val:
            root.left = insert_bst(root.left, key)
        else:
            root.right = insert_bst(root.right, key)
    return root


def get_height(node):
    if not node:
        return 0
    return node.height


def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    y = z.right
    T2 = y.left
    y.left = z
    z.right = T2
    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    return y


def right_rotate(y):
    x = y.left
    T3 = x.right
    x.right = y
    y.left = T3
    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))
    return x


def insert_avl(root, key):
    """Вставка в AVL-дерево"""
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert_avl(root.left, key)
    elif key > root.key:
        root.right = insert_avl(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    balance = get_balance(root)

    if balance > 1:
        if key < root.left.key:
            return right_rotate(root)
        else:
            root.left = left_rotate(root.left)
            return right_rotate(root)

    if balance < -1:
        if key > root.right.key:
            return left_rotate(root)
        else:
            root.right = right_rotate(root.right)
            return left_rotate(root)

    return root


if __name__ == "__main__":
    print("=== Тестування пошуку мінімального значення ===\n")
    
    # Тест 1: BST дерево
    print("1. Тестування BST дерева:")
    bst_root = None
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    
    for val in values:
        bst_root = insert_bst(bst_root, val)
    
    print("BST дерево:")
    print(bst_root)
    
    min_val_bst = find_min_in_bst(bst_root)
    
    print(f"Найменше значення в BST (ітеративно): {min_val_bst}")
    print()
    
    # Тест 2: AVL дерево
    print("2. Тестування AVL дерева:")
    avl_root = None
    values = [10, 20, 30, 25, 28, 27, 5, 15]
    
    for val in values:
        avl_root = insert_avl(avl_root, val)
    
    print("AVL дерево:")
    print(avl_root)
    
    min_val_avl = find_min_in_avl(avl_root)
    
    print(f"Найменше значення в AVL (ітеративно): {min_val_avl}")
    print()
    
    # Тест 3: Порожнє дерево
    print("3. Тестування порожнього дерева:")
    empty_min = find_min_in_bst(None)
    print(f"Найменше значення в порожньому дереві: {empty_min}")
    print()
    
    # Тест 4: Дерево з одним вузлом
    print("4. Тестування дерева з одним вузлом:")
    single_node = Node(100)
    single_min = find_min_in_bst(single_node)
    print(f"Найменше значення в дереві з одним вузлом (100): {single_min}")