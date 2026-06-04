#BST tree deleting a node

class node:
    def __init__( self,val):
        self .data=val
        self.left=self.right=None
def insert (root,val):
    if root is None:
        return node(val)
    elif val<root.data:
        root.left=insert(root.left,val)
    else:
        root.right=insert(root.right,val)
    return root
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=' ')
        inorder(root.right)
root=node(72)
root=insert(root,4)
root=insert(root,89)
root=insert(root,98)
root=insert(root,54)
root=insert(root,3)
root=insert(root,28)
print('Inorder:')
inorder(root)


# output:
#Inorder: 3 4 28 54 72 89 98
