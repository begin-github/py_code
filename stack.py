class Node:
    def __init__(self,x:int):
        self.val:int=x
        self.next:Node|None=None

class NodeStack:
    def __init__(self):
        self._peek :Node|None=None
        self._size :int =0

    def size(self):
        return self._size

    def isEmpty(self)->bool:
        return self.size()==0

    def push(self,val:int):
        node=Node(val)
        node.next=self._peek
        self._peek=node
        self._size+=1

    def pop(self)->int:
        num=self.peek()
        self._peek=self._peek.next
        self._size-=1
        return num

    def peek(self):
        if  self.isEmpty():
            raise IndexError("栈为空")
        return self._peek.val

    def to_list(self)->list[int]:
        nums=[]
        head=self._peek
        while head:
            nums.append(head.val)
            head=head.next
        nums.reverse()
        return nums


class ArrayStack:
    def __init__(self):
        self._stack:list[int]=[]
    def size(self):
         return len(self._stack)
    def isEmpty(self)->bool:
        return self.size()==0

    def push(self,val:int):
        self._stack.append(val)
    def pop(self)->int:
        if self.isEmpty():
            raise IndexError("栈为空")
        return self._stack.pop()

    def peek(self):
        if  self.isEmpty():
            raise IndexError("栈为空")
        return self._stack[-1]
    def to_list(self)->list[int]:
        return self._stack


if __name__ == "__main__":
    '''print("=" * 50)
    print("栈测试开始")
    print("=" * 50)

    # 创建栈
    stack = NodeStack()
    print(f"1. 创建空栈")
    print(f"   是否为空: {stack.isEmpty()}")  # True
    print(f"   栈大小: {stack.size()}")  # 0

    print("\n" + "=" * 50)

    # 测试入栈
    print("2. 测试入栈 (push)")
    test_values = [10, 7, 5, 3]
    for val in test_values:
        stack.push(val)
        print(f"   压入: {val}, 当前栈: {stack.to_list()}, 大小: {stack.size()}")

    print("\n" + "=" * 50)

    # 测试栈顶
    print("3. 测试栈顶 (peek)")
    print(f"   当前栈顶: {stack.peek()}")  # 3
    print(f"   栈内容: {stack.to_list()}")  # [10, 7, 5, 3]

    print("\n" + "=" * 50)

    # 测试出栈
    print("4. 测试出栈 (pop)")
    while not stack.isEmpty():
        val = stack.pop()
        print(f"   弹出: {val}, 剩余栈: {stack.to_list()}, 大小: {stack.size()}")

    print("\n" + "=" * 50)

    # 测试空栈异常
    print("5. 测试空栈异常")
    try:
        stack.pop()
    except IndexError as e:
        print(f"   捕获异常: {e}")  # 栈为空

    try:
        stack.peek()
    except IndexError as e:
        print(f"   捕获异常: {e}")  # 栈为空

    print("\n" + "=" * 50)
    print("测试完成")'''

    print("=" * 50)
    print("数组栈测试")
    print("=" * 50)

    # 1. 创建栈
    stack = ArrayStack()
    print(f"\n1. 创建空栈")
    print(f"   是否为空: {stack.isEmpty()}")
    print(f"   栈大小: {stack.size()}")

    # 2. 测试入栈
    print(f"\n2. 测试入栈 (push)")
    test_values = [10, 7, 5, 3, 8, 2]
    for val in test_values:
        stack.push(val)
        print(f"   压入: {val}, 当前栈: {stack.to_list()}, 大小: {stack.size()}")

    # 3. 测试栈顶
    print(f"\n3. 测试栈顶 (peek)")
    print(f"   当前栈顶: {stack.peek()}")
    print(f"   栈内容: {stack.to_list()}")

    # 4. 测试出栈
    print(f"\n4. 测试出栈 (pop)")
    while not stack.isEmpty():
        val = stack.pop()
        print(f"   弹出: {val}, 剩余栈: {stack.to_list()}, 大小: {stack.size()}")

    # 5. 测试空栈异常
    print(f"\n5. 测试空栈异常")
    try:
        stack.pop()
    except IndexError as e:
        print(f"   pop() 异常: {e}")

    try:
        stack.peek()
    except IndexError as e:
        print(f"   peek() 异常: {e}")

    # 6. 测试后进先出特性
    print(f"\n6. 验证后进先出 (LIFO)")
    lifo_stack = ArrayStack()
    lifo_stack.push(1)
    lifo_stack.push(2)
    lifo_stack.push(3)
    print(f"   入栈顺序: 1 → 2 → 3")
    print(f"   栈内容: {lifo_stack.to_list()}")
    print(f"   出栈顺序: ", end="")
    while not lifo_stack.isEmpty():
        print(lifo_stack.pop(), end=" ")
    print()

    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)