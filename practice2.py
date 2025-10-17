size = input()
list = []
ans=False
for x in range(size):
    str=input()
    tuple=str.split()
    list.add(tuple)
for coo in list:
    x1=int(coo[0])
    y1=int(coo[1])
    x2=int(coo[2])
    y2=int(coo[3])
    #edge case
    if((x1<0 and x2<0)or(x1>0 and x2>0)):
        ans=True
        break
    if(y1==y2 or y2!=0 or y1!=0):
        ans=True
        break
    
    a=(y2-y1)/(x2-x1)
if(ans):
    print(-1.0)