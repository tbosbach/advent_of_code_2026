import pprint
import sys
import math

#print(sys.argv)
#todo=[sys.argv[1]]
number=0
matrix=[]
llist=[]
lan=0

#x=[[3,1],[4,5],[1,2],[2,3]]
#print (x)
#x=sorted(x)
#print (x)
#exit(8)

i=0
longl=''
with open('input.txt', "r") as file:
    while line := file.readline().strip():
        longl+=line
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

