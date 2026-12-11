import math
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

#Seed: bvdhtkmq
#Password start: 1351
#Password length: 16

passstring='bvdhtkmq'
i=0
cutoff=0
print(passstring)
while len(passstring)+cutoff < 100000000000000+1351+16:
    i+=1
    for x in range(i,0,-1):
        passstring+=passstring[i-1+x-1]
    #print(i,passstring)
    passstring=passstring[i-cutoff:]
    cutoff+=i-cutoff

for x in range(100000000000000+1351-1-cutoff,100000000000000+1351-cutoff+15): # dthdmkthbqmktvth
    print(passstring[x],end='')
print()
exit(8)
    
def solve(l):
    print('+++++++++++++++')
    for a in l:
        print(a)
    print('----------------')
    exit(8)
    for a in l:
        print(a)
        print('s: ',a[0],a[1][0])
        #print(coords[a[1][0]])
        if a[0]=='final':
            if not a[1][0] in coords:
                exit(8) # should never be the case!
        if a[0]=='from':
            print('f: ',a[1][0],a[1][1],a[1][2])
            print(coords[a[1][2]])
            coords[a[1][0]]=[str(eval(coords[a[1][2]][0]+a[1][1][0])), str(eval(coords[a[1][2]][1]+a[1][1][1]))]
            print(a[1][0], eval(coords[a[1][2]][0]+a[1][1][0]), eval(coords[a[1][2]][1]+a[1][1][1]))
            print(coords[a[1][0]])
        if a[0]=='betw':
            print(a[1])
            print('b: ',a[1][0],a[1][1],a[1][2])
            print(coords[a[1][1]])
            print(coords[a[1][2]])
            # bx-ax/2 7-2=5  /2 +ax 2.5+2=4.5
            # by-ay/2 7-2=5  /2 +ay  ....
            coords[a[1][0]]=[str(math.floor((int(coords[a[1][2]][0])-int(coords[a[1][1]][0]))/2 + int(coords[a[1][1]][0]))), str( math.floor((int(coords[a[1][2]][1])-int(coords[a[1][1]][1]))/2 + int(coords[a[1][1]][1])) )]
            print(coords[a[1][0]])

def f(x,l):
    if not x in coords:
        ll=[]
        if x in searched:
            return 'xerror'
        else:
            print('?',x)
            searched.add(x)
            for a in listis:
                if x == a[0]:
                    print ('final: ',a)
                    coords[x]=a[1]
                    print ('call solve:')
                    l.insert(0,['final',a])
                    solve(l)
                    print()
                    print(l)
            for a in listbetw:
                if x == a[0]:
                    #print ('betw: ',a)
                    l.insert(0,['betw',a])
                    ll.insert(0,a[1])
                    ll.insert(0,a[2])
            for a in listfrom:
                if x == a[0]:
                    #print ('from: ',a)
                    l.insert(0,['from',a])
                    ll.insert(0,a[2])
            if len(ll)>0:
                print ('++++++++++++++++++++++++++++++')
                print(l)
                for y in ll:
                    f(y,l)
            else:
                return 'error'
    else:
        print('#######################################',x)
        print ('final: ',coords[x])
        print ('call solve:')
        l.insert(0,['final',[x ,coords[x]]])
        print()
        #print(l)
        solve(l)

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
            coords[a[0]]=b
        else:
            if ' is between ' in line:
                a = line.strip().split(' ')
                listbetw.append([a[0], a[3], a[5]])
                listbetw.append([a[5], a[3], a[0]])
                listbetw.append([a[3], a[0], a[5]])
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    listfrom.append([a[4], a[2].split(','), a[0]])
                    if a[4] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]
                    if a[0] in coords and not a[4] in coords:
                        coords[a[4]]=[str(eval(coords[a[0]][0]+a[2].split(',')[0]+'*-1')), str(eval(coords[a[0]][1]+a[2].split(',')[1]+'*-1'))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]
                    if a[0] in coords and not a[4] in coords:
                        coords[a[4]]=[str(eval(coords[a[0]][0]+a[2].split(',')[0]+'*-1')), str(eval(coords[a[0]][1]+a[2].split(',')[1]+'*-1'))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]
                    if a[0] in coords and not a[4] in coords:
                        coords[a[4]]=[str(eval(coords[a[0]][0]+a[2].split(',')[0]+'*-1')), str(eval(coords[a[0]][1]+a[2].split(',')[1]+'*-1'))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]
                    if a[0] in coords and not a[4] in coords:
                        coords[a[4]]=[str(eval(coords[a[0]][0]+a[2].split(',')[0]+'*-1')), str(eval(coords[a[0]][1]+a[2].split(',')[1]+'*-1'))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]
                    if a[0] in coords and not a[4] in coords:
                        coords[a[4]]=[str(eval(coords[a[0]][0]+a[2].split(',')[0]+'*-1')), str(eval(coords[a[0]][1]+a[2].split(',')[1]+'*-1'))]

with open('input.txt') as file:
    while line := file.readline():
            if ' is between ' in line:
                a = line.strip().split(' ')
                #listbetw.append([a[0], a[3], a[5]])
                if a[3] in coords and a[5] in coords and not a[0] in coords:
                    print ('CANDIDATE')
                    coords[a[0]]=[str(math.floor((int(coords[a[5]][0])-int(coords[a[3]][0]))/2 + int(coords[a[3]][0]))), str( math.floor((int(coords[a[5]][1])-int(coords[a[3]][1]))/2 + int(coords[a[3]][1])) )]
                if a[3] in coords and a[0] in coords and not a[5] in coords:
                    print ('CANDIDATE')
                    coords[a[5]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[3]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[3]][1])))) ]
                if a[5] in coords and a[0] in coords and not a[3] in coords:
                    print ('CANDIDATE')
                    coords[a[3]]=[str(math.floor((2*int(coords[a[0]][0])-int(coords[a[5]][0])))), str( math.floor((2*int(coords[a[0]][1])-int(coords[a[5]][1])))) ]
                #if a[5] in coords or a[0] in coords or a[3] in coords:
                    #print ('x W T F B E T W', a[3],a[5],a[0])
                #if not a[5] in coords and not a[0] in coords and not a[3] in coords:
                #    print ('W T F B E T W', a[3],a[5],a[0])
            else:
                if ' from ' in line:
                    a = line.strip().split(' ')
                    listfrom.append([a[0], a[2].split(','), a[4]])
                    if a[4] in coords and not a[0] in coords:
                        coords[a[0]]=[str(eval(coords[a[4]][0]+a[2].split(',')[0])), str(eval(coords[a[4]][1]+a[2].split(',')[1]))]
                        print ('E R R O R')
                    if a[0] in coords and not a[4] in coords:
                        coords[a[4]]=[str(eval(coords[a[0]][0]+a[2].split(',')[0]+'*-1')), str(eval(coords[a[0]][1]+a[2].split(',')[1]+'*-1'))]
                        print ('E R R O R')
                    #if not a[0] in coords and not a[4] in coords:
                        #print ('W T F', a[0],a[4])
print (coords['SHOVEL']) # as 17179,18476.
# PG is +18,-198 from X
# PG is +18,-198 from HDRPNG
# HDRPNG is between GDSFSD and RBVF
#print (coords['RBVF'])
#print (coords['GDSFSD'])
#print (coords['HDRPNG'])
#print (coords['PG'])
#print (coords['X']) # 14955,13453
exit(8)
# SHOVEL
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
