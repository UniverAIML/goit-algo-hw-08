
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

def sum_of_values_universal(root):
    """
    Універсальна функція для обчислення суми значень.
    Працює як для BST, так і для AVL дерев.
    """
    if root is None:
        return 0
    
    # Визначаємо, який атрибут використовувати для значення
    value = root.val if hasattr(root, 'val') else root.key
    
    return value + sum_of_values_universal(root.left) + sum_of_values_universal(root.right)

def sum_with_traversal_info(root, traversal_type="inorder"):
    """
    Обчислює суму з додатковою інформацією про порядок обходу.
    """
    values = []
    
    def traverse(node):
        if node is None:
            return 0
        
        value = node.val if hasattr(node, 'val') else node.key
        
        if traversal_type == "preorder":
            values.append(value)
            traverse(node.left)
            traverse(node.right)
        elif traversal_type == "inorder":
            traverse(node.left)
            values.append(value)
            traverse(node.right)
        else:  # postorder
            traverse(node.left)
            traverse(node.right)
            values.append(value)
        
        return value
    
    if root:
        traverse(root)
    
    return sum(values), values


# Функції для створення дерев (з попереднього завдання)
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
    print("Tecтування обчислення суми всіх значень\n")
    
    values = [1, 3, 7, 4, 6, 2, 5, 8, 10] # не повинно бути дублікатів, для AVL

    # Тест 1: BST дерево
    print("1. Тестування BST дерева:")
    bst_root = None

    
    for val in values:
        bst_root = insert_bst(bst_root, val)
    
    print("BST дерево:")
    print(bst_root)
    
    sum_bst_universal = sum_of_values_universal(bst_root)
    
    print(f"Сума значень в BST: {sum_bst_universal}")
    print(f"Перевірка (сума списку): {sum(values)}")
    print()
    
    # Тест 2: AVL дерево
    print("2. Тестування AVL дерева:")
    avl_root = None
    
    for val in values:
        avl_root = insert_avl(avl_root, val)
    
    print("AVL дерево:")
    print(avl_root)
    
    sum_avl_universal = sum_of_values_universal(avl_root)
    
    print(f"Сума значень в AVL: {sum_avl_universal}")
    print(f"Перевірка (сума списку): {sum(values)}")
    print()
    
    # Тест 3: Обхід з інформацією про порядок
    print("3. Тестування різних типів обходу:")
    small_bst = None
    
    for val in values:
        small_bst = insert_bst(small_bst, val)
    
    print("Мале BST дерево:")
    print(small_bst)
    
    sum_inorder, values_inorder = sum_with_traversal_info(small_bst, "inorder")
    sum_preorder, values_preorder = sum_with_traversal_info(small_bst, "preorder") 
    sum_postorder, values_postorder = sum_with_traversal_info(small_bst, "postorder")
    
    print(f"Inorder обхід: {values_inorder}, сума: {sum_inorder}")
    print(f"Preorder обхід: {values_preorder}, сума: {sum_preorder}")
    print(f"Postorder обхід: {values_postorder}, сума: {sum_postorder}")
    print()
