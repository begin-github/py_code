class MyList:
    def __init__(self):
        self.capacity=10
        self.array=[0]*self.capacity
        self.size=0
        self.enlarge=2

    def _size(self):
        return self.size

    def _capacity(self):
        return self.capacity

    def get(self,index:int):
        if index<0 or index>=self.size:
            raise IndexError("索引越界")
        return self.array[index]

    def set(self,num:int,index:int):
        if index<0 or index>=self.size:
            raise IndexError("索引越界")
        self.array[index]=num

    def add(self,num):
        if self.size==self.capacity:
            self.extend_capacity()
        self.array[self.size]=num
        self.size+=1

    def insert(self,num:int,index:int):
        if index<0 or index>=self.size:
            raise IndexError("索引越界")
        if self.size == self.capacity:
            self.extend_capacity()
        for i in range(self.size,index,-1):
            self.array[i]=self.array[i-1]
        self.array[index]=num
        self.size+=1

    def remove(self,index:int):
        if index < 0 or index > self.size:
            raise IndexError("索引越界")
        num=self.array[index]
        for i in range(index,self.size-1):
            self.array[i]=self.array[i+1]
        self.size-=1
        return num

    def extend_capacity(self):
        self.array=self.array+[0]*self.capacity*(self.enlarge-1)
        self.capacity=len(self.array)

    def to_array(self):
        return self.array[:self.size]
if __name__=="__main__":
    list=MyList()
    list.add(2)
    list.add(5)
    list.add(7)
    list.add(1)
    list.add(9)
    list.add(4)
    list.insert(6,0)


    print(list.to_array())
