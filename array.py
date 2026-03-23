import random

def random_access(nums:list[int])->int:
    random_index=random.randint(0,len(nums)-1)
    random_num=nums[random_index]
    return random_num

def insert(nums:list[int],num:int,index:int):
    for i in range(len(nums)-1,index,-1):
        nums[i]=nums[i-1]
    nums[index]=num

def remove(nums:list[int],index:int):
    for i in range(index,len(nums)-1):
        nums[i]=nums[i+1]

def find(nums:list[int],target:int)->int:
    for i in range(len(nums)):
        if nums[i]==target:
            return i
    return -1
def extend(nums:list[int],enlarge:int):
    res=[0]*(len(nums)+enlarge)
    for i in range(len(nums)):
        res[i]=nums[i]
    return res
if __name__=="__main__":

    nums: list[int]=[1,2,3,4,5]
    print(nums)
    insert(nums,10,2)
    print(nums)
    remove(nums,1)
    print(nums)
    print(find(nums,3))
