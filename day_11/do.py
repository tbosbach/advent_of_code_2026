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

array=[[[0 for _ in range(100)] for _ in range(51)] for _ in range(5)]
searched=set()

def walk(maze,robot,before,position,way):
    #print (maze,robot,before,position,way)
    x=position[0]
    y=position[1]
    x2=0
    y2=0
    d=''
    r=0
    for a in range(4): # check all 4 surroundings
        #print('a:',a)
        match a:
            case 0: 
                x2=x+1
                y2=y
                d='R'
            case 1: 
                x2=x-1
                y2=y
                d='L'
            case 2: 
                x2=x
                y2=y+1
                d='D'
            case 3: 
                x2=x
                y2=y-1
                d='U'
        #print('a',array[maze][y2][x2],x2,y2)
        if (not (before[0] == x2 and before[1] == y2)) and x2 >-1 and y2 >-1: # dont walk back where you came from
            match array[maze][y2][x2]:
                # case '': no need to check - end - die path
                # case '#': no need to check - end - die path
                # case 0: no need to check - end - die path
                # case '@':
                 case 'S': 
                    print('-------------S',maze,robot,way+d)
                    print('hgfjghfghfj',len(way+d))
                    global sumdist
                    sumdist+=1
                    return [maze,robot,way+d]
                 case '.': 
                    #print('.',way,x2,y2)
                    r = walk(maze,robot,position,[x2,y2],way+d)
    return r
# x -
# y |
#mein array ist aber y x

print('-----------new maze-----------')
x=0
y=0
maze=0
robots=[]
acc=2026
  #1 acc = -136187547235884 - acc if acc < -68248182444838
  #2 acc = -29358381015044 - acc
  #3 acc = acc + -891
with open('input.txt') as file:
    list = {}
    while line := file.readline():
        line = line.strip()
        print('l:',line)
        a=line.split('acc = ')
        b=a[1].split(' ')
        if len(b)==3:
            print('3')
            #a[1].replace('acc',str(acc))
            #print(a[1])
            acc=int(eval(a[1]))
            print(acc)
        else:
            if len(b)==7:
                print('7')
                a[1].replace('acc',str(acc))
                c=a[1].split(' if ')
                if eval(c[1]):
                    acc=int(eval(c[0]))
                print(acc)
            else:
                print('!!!!!!!!!!!!!!!!!',len(b))
print(acc) #114416610143
exit(8)
print('----------------------')
print (robots)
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
