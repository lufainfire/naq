str="20 19"
inp=str.split()
size=int(inp[0])
max=int(inp[1])
list=[]
print(len(list))
for x in range(size):
    num=int(input())
    if num in list:
        pass
    else:
        list.append(num)
if(len(list)<=max):
    print(len(list))
else:
    print(max)
