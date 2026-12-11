import math
dist=0
distx=0

lastchar='r'
sumdist=1
x=0
y=0
listis=[]
listbetw=[]
listfrom=[]

array=[[0 for _ in range(140)] for _ in range(140)]
searched=set()

print('-----------new maze-----------')
x=0
y=0
maze=0
robots=[]
with open('input.txt') as file:
    list = {}
    while line := file.readline():
        line = line.strip()
        for index,char in enumerate(line):
            array[y][index]=char
        y+=1
print('----------------------')
# set corners
if array[0][0]=='.':array[0][0]='F'
if array[0][139]=='.':array[0][139]='7'
if array[139][0]=='.':array[139][0]='L'
if array[139][139]=='.':array[139][139]='J'
print (array[0])
for x,line in enumerate(robots):
    for y,char in enumerate(line):
        match char:
            case '.':
                # go around and look if end is pointing to us
                # right

                
                exit(8)
#               x   y
#print(array[0][0])
#print(array[0][1])
#print(array[0][2])
for i,r in enumerate(robots):
    print('----------------------R',i)
    #def walk(maze,robot,before,position,way):
    print(walk(r[0],i,[r[1]-1,r[2]],[r[1],r[2]],''))
    #exit(8)
print('----------------------')
print(sumdist) # wrong assumption: 37021630464
exit(8)
r=''
print('................')
for x in coords:
    print(x,coords[x])
print('................')
print (coords['X'])
exit(8)
while r!='xerror':
    #r=f('SHOVEL',[])
    r=f('X',[])
    print(r)

print('................')
items=list(coords.keys()).sorted()
for x in items:
    print(coords[x])
print('................')
print (coords['X'])
exit(8)

print(array)
for x in range(len(array)): # bis unten
    for y in range(len(array[x])): # bis rechts
        #print(array[x][y])
        if array[x][y]=='#': # wenn start
            for j in range(x,len(array)): # bis unten
                if y+1<len(array[y]): # check ob ende rechts
                    for i in range(y+1,len(array[x])): # bis ende rechts von start:
                        if array[j][i]=='#': # wenn 2. baum gefunden
                            # check square for position
                            distx= j-x # distance unten
                            dist = i-y # distance rechts
                            if x+dist<len(array) and j+dist <len(array) and y-distx >=0 and i-distx >=0: # check ob ende unten + links
                                if array[x+dist][y-distx] == '#' and array[j+dist][i-distx] == '#': # check 3.+4. baum existiert
                                    sumdist+=1
                                    print (x,y)

print (sumdist) # 390 # 2. 2408
exit(7)

#{'r': 181, 'y': 270, 'g': 214, 'v': 152, 'o': 236} >>> 6*181+5+151*6+4+213*6+5+269*6+5+6*235 6421 too high 6313 typo

index=[0,0,0]
value=[0,0,0]
for k,v in list.items():
    if v>=6:
        print(k,v)

    if (v>=value[0]):
        value[2]=value[1]
        value[1]=value[0]
        value[0]=v
        index[2]=index[1]
        index[1]=index[0]
        index[0]=k

print(value)
print(index)
#812*908*447= 329571312

index=[0,0,0]
value=[0,0,0]
for k,v in list.items():
    if v<=2:
        print(k,v)

    if (v>=value[0]):
        value[2]=value[1]
        value[1]=value[0]
        value[0]=v
        index[2]=index[1]
        index[1]=index[0]
        index[0]=k

print(value)
print(index)
#741*335*640= 158870400
