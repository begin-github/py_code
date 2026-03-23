class Node:
    def __init__(self,x:int):
        self.val:int=x
        self.next:Node|None=None
        self.prev:Node|None=None

class deque:
    def __init__(self):
        self._front:Node|None=None
        self._rear:Node|None=None
        self._size:int=0

    def size(self):
        return self._size

    def isEmpty(self)->bool:
        return self._size==0

    def push(self,x:int):
        node=Node(x)
        if self.isEmpty():
            self._front=self._rear=node


