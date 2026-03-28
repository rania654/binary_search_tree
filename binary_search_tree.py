class treenode:
    def __init__ (self,data):
        self.data = data
        self.leftnode = None
        self.rightnode = None

    def insert(self,root,k):
        if root == None:
            return treenode(k)
        if root.data > k:
            root.leftnode = self.insert(root.leftnode, k)
        else:
            root.rightnode = self.insert(root.rightnode, k)
        return root


root = None

for i in range(5):
    user = int(input("Say a number: "))
    if root == None:
        root = treenode(user)
    else:
        root.insert(root,user)    
