
class Node:
    def __init__(self, x: int):
        self.val = x
        self.next: Node | None = None

class NodeQueue:
    def __init__(self):
        self.front: Node | None = None  # 头结点
        self.rear: Node | None = None  # 尾节点
        self._size: int = 0

    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self.size() == 0

    def push(self, num: int):
        node = Node(num)
        if self.front is None:
            self.front = node
            self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self._size += 1

    def pop(self) -> int:
        num = self.peek()
        self.front = self.front.next
        self._size -= 1
        return num

    def peek(self):
        if self.is_empty():
            raise IndexError("栈为空")
        return self.front.val

    def to_list(self) -> list[int]:
        queue = []
        temp = self.front
        while temp:
            queue.append(temp.val)
            temp = temp.next
        return queue


class ArrayQueue:
    def __init__(self, size: int):
        self._nums: list[int] = [0] * size
        self._front: int = 0
        self._size: int = 0

    def capacity(self):
        return len(self._nums)

    def size(self) -> int:
        return self._size

    def is_empty(self)->bool:
        return self._size == 0

    def push(self, num: int):
        if self.size()==self.capacity():
            raise IndexError("队列已满")
        rear=(self._front+self._size)%self.capacity()
        self._nums[rear] =num
        self._size +=1

    def pop(self) -> int:
        num: int = self.peek()
        self._front = (self._front + 1) % self.capacity()
        self._size -= 1
        return num

    def peek(self) -> int:
        if self.is_empty():
            raise IndexError("队列为空")
        return self._nums[self._front]

    def to_list(self) -> list[int]:
        res=[]
        index: int = self._front
        for i in range(self.size()):
            index=index%self.capacity()
            res.append(self._nums[index])
            index +=1
        return res

if __name__ == "__main__":
    """print("=" * 50)
    print("链表队列测试")
    print("=" * 50)

    # 1. 创建队列
    queue = NodeQueue()
    print(f"\n1. 创建空队列")
    print(f"   是否为空: {queue.is_empty()}")
    print(f"   队列大小: {queue.size()}")

    # 2. 测试入队
    print(f"\n2. 测试入队 (push)")
    test_values = [10, 20, 30, 40, 50]
    for val in test_values:
        queue.push(val)
        print(f"   入队: {val}, 队列: {queue.to_list()}, 大小: {queue.size()}")

    # 3. 测试队首
    print(f"\n3. 测试队首 (peek)")
    print(f"   队首元素: {queue.peek()}")
    print(f"   队列内容: {queue.to_list()}")

    # 4. 测试出队
    print(f"\n4. 测试出队 (pop)")
    while not queue.is_empty():
        val = queue.pop()
        print(f"   出队: {val}, 剩余队列: {queue.to_list()}, 大小: {queue.size()}")

    # 5. 测试空队列异常
    print(f"\n5. 测试空队列异常")
    try:
        queue.pop()
    except IndexError as e:
        print(f"   pop() 异常: {e}")

    try:
        queue.peek()
    except IndexError as e:
        print(f"   peek() 异常: {e}")

    # 6. 测试先进先出特性
    print(f"\n6. 验证先进先出 (FIFO)")
    fifo_queue = NodeQueue()
    print(f"   入队顺序: ", end="")
    for i in range(1, 6):
        fifo_queue.push(i)
        print(f"{i} ", end="")

    print(f"\n   出队顺序: ", end="")
    while not fifo_queue.is_empty():
        print(f"{fifo_queue.pop()} ", end="")
    print()

    # 7. 测试混合操作
    print(f"\n7. 测试混合操作")
    mix_queue = NodeQueue()
    mix_queue.push(1)
    mix_queue.push(2)
    print(f"   入队1,2后: {mix_queue.to_list()}")
    print(f"   出队: {mix_queue.pop()}")
    mix_queue.push(3)
    print(f"   入队3后: {mix_queue.to_list()}")
    print(f"   出队: {mix_queue.pop()}")
    print(f"   出队: {mix_queue.pop()}")
    print(f"   最终队列: {mix_queue.to_list()}")

    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)"""

    print("测试开始")

    q = ArrayQueue(3)
    print(f"初始: 容量={q.capacity()}, 大小={q.size()}, 空={q.is_empty()}")

    # 入队
    print("\n入队测试:")
    q.push(10)
    print(f"push(10): {q.to_list()}, size={q.size()}")
    q.push(20)
    print(f"push(20): {q.to_list()}, size={q.size()}")
    q.push(30)
    print(f"push(30): {q.to_list()}, size={q.size()}")

    # 测试满队列
    print("\n满队列测试:")
    try:
        q.push(40)
    except IndexError as e:
        print(f"push(40) 失败: {e}")

    # 出队
    print("\n出队测试:")
    print(f"pop(): {q.pop()}, 队列: {q.to_list()}, size={q.size()}")
    print(f"pop(): {q.pop()}, 队列: {q.to_list()}, size={q.size()}")

    # 继续入队（测试循环）
    print("\n继续入队:")
    q.push(40)
    print(f"push(40): {q.to_list()}, size={q.size()}")
    q.push(50)
    print(f"push(50): {q.to_list()}, size={q.size()}")

    # 查看队首
    print(f"\n队首: {q.peek()}")

    # 清空
    print("\n清空队列:")
    while not q.is_empty():
        print(f"pop(): {q.pop()}, 剩余: {q.to_list()}")

    # 测试空队列
    print("\n空队列测试:")
    try:
        q.pop()
    except IndexError as e:
        print(f"pop() 异常: {e}")

    print("\n测试完成")
