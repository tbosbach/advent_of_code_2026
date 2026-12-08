import numpy
import pprint
import sys
import math

#print(sys.argv)
#todo=[sys.argv[1]]
number=0
matrix=numpy.array([0]*40*40).reshape(40,40)
#llist=set()
llist=[]
lan=0

#x=[[3,1],[4,5],[1,2],[2,3]]
#print (x)
#x=sorted(x)
#print (x)
#exit(8)

with open('input.txt', "r") as file:
    while line := file.readline().strip():
        a = line.split('-')
        b = a[1].split(',')
        for c in b:
            llist.append([int(a[0]),int(c)])
            llist.append([int(c),int(a[0])])
print (len(llist))
llist=sorted(llist)
a=llist[0][0]
b=llist[0][1]
list2=[]
list3=[]
list4=[]
last=llist[0][0]
i=-1
j=-1
for x in llist:
    j+=1
    i+=1
    if not(last==x[0]):
        match i:
            case 2: 
                list2.append(llist[j-1])
                list2.append(llist[j-2])
            case 3: 
                list3.append(llist[j-1])
                list3.append(llist[j-2])
                list3.append(llist[j-3])
            case 4: 
                list4.append(llist[j-1])
                list4.append(llist[j-2])
                list4.append(llist[j-3])
                list4.append(llist[j-4])
        i=0
    last=x[0]
print (list3,len(list3))
print (list2,len(list2))
#with open('inputx2.txt', "w") as file:
    #for x in list2:
        #file.write(str(x)+'\n')
#with open('inputx3.txt', "w") as file:
    #for x in list3:
        #file.write(str(x)+'\n')
#with open('inputx4.txt', "w") as file:
    #for x in list4:
        #file.write(str(x)+'\n')

for x in range(8):#list2:
    last=0
    k=1
    print(x,'----------',list2[x])
    a=list2[x][1]
    matrix[0][0]=list2[x][0]
    print(a)
    if x==0:
        matrix[0][1]=a
    else:
        if x==1:
            matrix[1][0]=a
    found=False
    while not found:
    #while True:
        k+=1
        for i in list3:
            if a in i: 
                print (i)
                if i[1]==a and last != i[0] and not found:
                    found=True
                    last = a
                    a=i[0]
                    if x==0:
                        matrix[0][k]=a
                    else:
                        if x==1:
                            matrix[k][0]=a
                    #print('.......',a)
                    list3.remove(i)
                    list3.remove([i[1],i[0]])
        print('+++++++++++',a)
        if not found: break
        found=False
    print('####### ',k)
print(len(list3))
#exit(8)
print(matrix)

k=0
for a in matrix[0][1:]:
    k+=1
    print(a)
    found=False
    while not found:
        for i in list4:
            if a in i: 
                print (i)
                #if i[0]==a and not found:
                if i[1]==a:
                    found=True
                    print('.......',a)
                    matrix[1][k]=i[0]
                    list4.remove(i)
        #print('+++++++++++',a)
        if not found: break
        #found=False
print(matrix)

c=0
for b in matrix[1:]:
    c+=1
    k=0
    if c+1<40:
        for a in matrix[c][1:]:
            k+=1
            print(a)
            before=matrix[c][k-1]
            if k+1 <40:
                after=matrix[c][k+1]
            else:
                after=before
            above=matrix[c-1][k]
            found=False
            f=set()
            while not found:
                for i in list4:
                    if a in i and not before in i and not after in i and not above in i: 
                        print (i)
                        if i[1]==a:
                            f.add(i[0])
                            found=True
                            #print('.......',a)
                            matrix[c+1][k]=i[0]
                            #list4.remove(i)
                        #if i[0]==a and not found:
                        if i[0]==a:
                            f.add(i[1])
                            found=True
                            #print('.......',a)
                            matrix[c+1][k]=i[1]
                            #list4.remove(i)
                if len(f) >1: 
                    print(f)
                    print(matrix[c+1][k-1])
                    for i in list4:
                        if list(f)[0] in i and matrix[c+1][k-1] in i or list(f)[1] in i and matrix[c+1][k-1] in i: 
                            print('a',i)
                            if i[0]==matrix[c+1][k-1]: matrix[c+1][k]=i[1]
                            else: matrix[c+1][k]=i[0]
                print('+++++++++++',matrix[c+1][k])
                if not found: break
                #found=False

print(matrix)
print(matrix[20][20]) # 947 too low # 1298 right
print(matrix[19][19]) # 1480 too high, someone else
x=0
print('{:2s}:'.format(str(x)),end='')
for a in range(40):
    print (' {:4s}'.format(str(a)),end='')
print()
for b in matrix:
    for sy in range(1):
        y=0
        print('{:2s}:'.format(str(x)),end='')
        for a in matrix[0]:
            print (' {:4s}'.format(str(matrix[x][y])),end='')
            y+=1
        print()
    x+=1
print(2,len(list2))
print(3,len(list3))
print(4,len(list4))
exit(8)
for x in llist:
    print(x)
while true:
    line=longl
    n=1
    found=False
    #print('-----------------',line)
    while not found:
        l=[]
        print(math.ceil(len(line) / n))
        for i in range(n):
            l.append('?')
        print (l)
        error=False
        for i in range(math.ceil(len(line) / n)): # 0...-1
            for j in range(n):
                print(i*n+j)
                if i*n+j<len(line):
                    if not line[i*n+j] == '?': # farbe auf position muss vergleichen, else OK
                        if l[j]=='?': # vergleich bisher wildcard OK
                             l[j]=line[i*n+j] # nun nicht mehr
                        else: # vergleich beides
                            if not line[i*n+j] == l[j]: # wenn farbe nicht stimmt
                                print('FAIL')
                                error=True
                if error:
                    break
            if error:
                break
        # vergleich bewerten oder n+1
        if error:
            n+=1
        else:
            print('FOUND')
            found=True
            number+=n

    print(number) #7835 2:1832
    exit(3)
print(number)
exit(1)
#print(matrix)
#print(llist)
matrix=sorted(matrix)
llist=sorted(llist)
for x in llist:
    for y in matrix:
        if x>=y[0]:
            if x<=y[1]:
                number+=1
                break
#print(x)
                        #number+=x
print(number)
# 874
file.close()

