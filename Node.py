class Node:
    def __init__(self,x:int):
        self.val=x
        self.next:Node|None=None

def insert(n0:Node,p:Node):
    p.next=n0.next
    n0.next=p

def remove(n0:Node):
    if not n0.next:
        return
    n0.next=n0.next.next

def access(head:Node,index:int)->Node |None:
    for _ in range(index):
        if not head:
            return None
        head=head.next
    return head

def find (head:Node,target:int)->int:
    index=0
    while head:
        if target==head.val:
            return index
        index +=1
        head=head.next
    return -1

if __name__=="__main__":
    n0=Node(1)
    n1=Node(3)
    n2=Node(2)
    n3=Node(5)
    n4=Node(4)
    n0.next=n1
    n1.next=n2
    n2.next=n3
    n3.next=n4




