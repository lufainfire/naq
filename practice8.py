import math
team_red=0
team_yellow=0
button=[144, 84]
for x in range(20):
    str=input()
    list=str.split()
    flag=True
    red=[]
    yellow=[]
    for y in range(int(list[0])):
        p=[int(list[2*y+1]),int(list[2*y+2])]
        if(flag):
            red.append(math.dist(p,button))
            flag=not flag
        else:
            flag = not flag
            yellow.append(math.dist(p,button))
    red.sort()
    yellow.sort()
    for x in red:
        if(len(yellow)==0):
            team_red+=1
        elif(x<yellow[0]):
            print("\n red \n")
            print(x,yellow[0])
            team_red+=1
    for x in yellow:
        if(len(red)==0):
            team_yellow+=1
        elif(x<red[0]):
            print("\n yellow \n")
            print(x, red[0])
            team_yellow+=1
print(team_red, team_yellow)

