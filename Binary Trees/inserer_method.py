class Node:
    def __init__(self,key,left=None,right=None):
        self.key = key
        self.left = left
        self.right = right

class Tree:
    def __init__(self, root):
        self.root = root
    def is_empty(self):
        return self.root == None
    def left_sub_tree(self):
        return Tree(self.root.left)
    def right_sub_tree(self):
        return Tree(self.root.right)    
    def in_order_traversal(self):
        if self.is_empty():
            return None
        else:
            self.left_sub_tree().in_order_traversal()
            print(self.root.key,end="--")
            self.right_sub_tree().in_order_traversal()
    def pre_order_traversal(self):
        if self.is_empty():
            return None
        else:
            print(self.root.key,end="--")
            self.left_sub_tree().pre_order_traversal()
            self.right_sub_tree().pre_order_traversal()
    def post_order_traversal(self):
        if self.is_empty():
            return None
        else:
            self.left_sub_tree().post_order_traversal()
            self.right_sub_tree().post_order_traversal()      
            print(self.root.key,end="--") 
    def length(self):
        if self.is_empty():
            return 0
        else:
            return 1 + self.left_sub_tree().length() + self.right_sub_tree().length()
    def height(self):
        if self.is_empty():
            return -1
        else:     
            left_height = self.left_sub_tree().height()
            right_height = self.right_sub_tree().height()
            return 1 + max(left_height, right_height)   
    def find(self, valeur):
        if self.is_empty():
            return False
        if self.root.key == valeur:
            return True
        return self.left_sub_tree().find(valeur) or self.right_sub_tree().find(valeur)    
    def breadth_first_traversal(self):
        f = Creefile()
        file_emfiler(f,self.root)
        while not file_est_vide(f):
            node = file_defiler(f)
            print(node.key, end="--")
            if node.left!=None:
                file_emfiler(f,node.left)
            if node.right != None:
                file_emfiler(f,node.right)
    def inserer(self, valeur):
        if self.is_empty():
            self.root = Node(valeur)  
        if valeur < self.root.key:
            if self.root.left == None:
                self.root.left = Node(valeur)
            self.left_sub_tree().inserer(valeur)
        if valeur > self.root.key:
            if self.root.right == None:
                self.root.right = Node(valeur)
            self.right_sub_tree().inserer(valeur)    
    
binary_root = Node(13, left=Node(6, left=Node(4, left=None, right=Node(5)), right=Node(9, left=Node(7),
 right=None)), right=Node(17, left=Node(15), right=Node(20)))
binary_test_tree = Tree(binary_root)


binary_test_tree.in_order_traversal() 
print('\n')
binary_test_tree.inserer(8)
binary_test_tree.in_order_traversal() 
