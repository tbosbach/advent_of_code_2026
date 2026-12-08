dist=0
distx=0

lastchar='r'
sumdist=0
x=0
y=0
listis=[]
listbetw=[]
listfrom=[]

array=[[0 for _ in range(141)] for _ in range(141)]
#   1 BSMR is at 16449,13996
#  2 QTGKQC is between PQCJC and MJQQDQ
#  3 JCW is -330,+216 from NCVDFW

coords={}
searched=set()
def f(x,l):
    if x in searched:
        return 'error'
    else:
        searched.add(x)
        for a in listis:
            if x == a[0]:
                print ('final: ',a,l)
                coords[x]=a[1]
                print ('call solve:')
        for a in listbetw:
            if x == a[0]:
                #print ('betw: ',a)
                l.append(a[1])
                l.append(a[2])
        for a in listfrom:
            if x == a[0]:
                #print ('from: ',a)
                l.append(a[2])
        if len(l)>0:
            #print(l)
            for y in l:
                f(y,l)
        else:
            return 'error'

with open('input.txt') as file:
    list = {}
    while line := file.readline():
        if 'SHOVEL' in line:
            print(line.rstrip())
        y=0
        if ' is at ' in line:
            a = line.strip().split(' ')
            b = a[3].split(',')
            listis.append([a[0], b])
        else:
            if ' is between ' in line:
                a = line.strip().split(' ')
                listbetw.append([a[0], a[3], a[5]])
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                else:
                    print ('E R R O R')


# SHOVEL
r=''
while r!='error':
    r=f('SHOVEL',[])

for x,y in coords.items():
    print(x,y)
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
