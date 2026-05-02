class librarymanager:
    def __init__(self,book_id,book_name):
        self.book_id=book_id
        self.book_name=book_name
        self.left=None
        self.right=None
class librarybst:
    #insert function
    def insert(self,root,book_id,book_name):
        if root is None:
            return librarymanager(book_id, book_name)
        if book_id<root.book_id:
            root.left=self.insert(root.left,book_id,book_name)
        elif book_id>root.book_id:
            root.right=self.insert(root.right,book_id,book_name)
        return root 
    # search function
    def search(self,root,book_id):
        if root is None:
            return root 
        elif root.book_id==book_id:
            root.left=self.search(root.left,book_id)
        else:
            root.right=self.search(root.right ,book_id)
            #inorder
    def inorder(self,root):
        if root is None:
            return
            self.inorder(root.left)
            print(root.book_id,"",root.book_name)
            self.inorder(root.right)
            #preorder
    def preorder(self,root):
        if root is None:
            return
            print(root.book_id,"",root.book_name)
            self.preorder(root.left)
            self.preorder(root.right)
            #postorder
    def postorder(self,root):
        if root is None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.book_id,"",root.book_name)
        #count_nodes
    def count_nodes(self,root):
        if root is None:
            return 0
        return 1 +self.count_nodes(root.left)+self.count_nodes(root.right)
    #count_leaves
    def count_leaves(self,root):
        if root is None:
            return 0 
        if root.left==None and root.right==None:
            return 1
        self.count_leaves(root.left)+self.count_leaves(root.right)
# main program
tree=librarybst()
root=None
while True:
    print("1.Insert Book")
    print(" 2.search Book")
    print(" 3.Inorder")
    print(" 4.Preorder")
    print(" 5.Postorder")
    print(" 6.Count Nodes")
    print(" 7.Count Leaves")
    print(" 8.Exit")
    choice=int(input("Enter Your Choice:"))
    if choice==1:
        book_id=int(input("enter book id :"))
        book_name=input("enter book name :")
        root=tree.insert(root,book_id,book_name)
    elif choice==2:
        search_id=int(input("enter id to search :"))
        print(search_id)
        result=tree.search(root,search_id)
        if result:
            print("found",result.book_id,result.book_name)
        else:
            print("invalid output")
    elif choice==3:
        print("INORDER")
        tree.inorder(root) 
    elif choice==4:
        print("PREORDER")
        tree.preorder(root) 
    elif choice==5:
      print("POSTORDER")
      tree.postorder(root) 
    elif choice==6:
        print("countnodes =",tree.count_nodes(root))
    elif choice==7:
          print("countleaves=",tree.count_leaves(root))
    elif choice==8:
        break