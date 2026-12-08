dist=0
distx=0

lastchar='r'
sumdist=0
x=0
y=0
array=[[0 for _ in range(141)] for _ in range(141)]
with open('input.txt') as file:
    list = {}
    while line := file.readline():
        print(line.rstrip())
        y=0
        for char in line.rstrip():
            array[x][y]=char
            y+=1
        x+=1

#print(array)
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
