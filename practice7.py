size=int(input())
str=input()
team=list(map(int, str.split()))
str=input()
score=sorted(map(int, str.split()), reverse=True)
def cumsum(x):
    cs = [0,]
    for xi in x:
        cs += [cs[-1] + xi]
    return cs[1:]
score_s = cumsum(score)
# team_s = cumsum(team)
max=0
for x in range(0,size):
    avg=(float(team[x])+float(score_s[x]))/(x+1)
    if(max<avg):
        max=avg
print(max)