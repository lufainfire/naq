list = []
str="591 297 710"
tuple=str.split()
list.append(tuple)

str="583 290 710"
tuple=str.split()
list.append(tuple)

str="7 7"
tuple=str.split()
list.append(tuple)


r =  int(list[0][0])-int(list[1][0])
g =  int(list[0][1])-int(list[1][1])
b =  int(list[0][2])-int(list[1][2])
s1= int(list[2][0])
s2=int(list[2][1])
special1=s1
special2=s2


if(r>0):
    if(s1>=r):
        s1-=r
        r=0
    else:
        r-=s1
        s1=-1
if(b>0):
    if(s2>=b):
        s2-=b
        b=0
    else:
        b-=s2
        s2=-1
total=0
if(s1>=0 and s2>=0):
    total+=s1+s2
else:
    total=-1

if(g>0):
    if(total>=g):
        total-=g
        g=0
    else:
        g-=total
        total=-1

if(total>=0):
    print(special1+special2-total)
else:
    print(-1)