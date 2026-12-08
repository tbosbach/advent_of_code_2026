import pprint
import sys
import math

#print(sys.argv)
#todo=[sys.argv[1]]
number=0
matrix=[]
llist=set()
lan=0

#x=[[3,1],[4,5],[1,2],[2,3]]
#print (x)
#x=sorted(x)
#print (x)
#exit(8)

i=0
j=0
longl=''
# [2] [*6] [0->9] [/2] [5] [1->9] [oct] [bksp] [*7]

def calc(a):
    loist=set()
    for x in a:
        for b in range(9):
            lan=x
            match b:
                case 0: #[2]
                    lan=lan*10+2
                case 1: #[*6]
                    lan*=6
                case 2: #[0->9]
                    lan=int(str(lan).replace('0','9'))
                case 3: #[/2]
                    lan=math.floor(lan/2)
                case 4: #[5]
                    lan=lan*10+5
                case 5: #[1->9]
                    lan=int(str(lan).replace('1','9'))
                case 6: #[oct]
                    lan=(int(str(oct(lan))[2:]))
                case 7: #[bksp]
                    if lan<10:
                        lan=0
                    else:
                        lan=int(str(lan)[:-1])
                case 8: #[*7]
                    lan*=7
            if not lan>=10000:
                #if not lan in llist: print ('.',end='')
                loist.add(lan)
    return loist

i=0
last=-1
nun=0
llist.add(0)
#print(llist)
while last < nun:
    last = nun
    i+=1
    print(i)
    ret = calc(llist)
    #print(ret)
    merged = llist.union(ret)
    llist = merged
    nun = sum(list(llist))

    
    print(sum(list(llist))) # 19034 2: 40859409 too low rewrite: 41401153

exit(8)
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

