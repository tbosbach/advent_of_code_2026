import concurrent.futures
import pprint
import sys
import math
import os

#print(sys.argv)
#todo=[sys.argv[1]]
number=0

#x=[[3,1],[4,5],[1,2],[2,3]]
#print (x)
#x=sorted(x)
#print (x)
#exit(8)

i=0
j=0
longl=''
# [2] [*6] [0->9] [/2] [5] [1->9] [oct] [bksp] [*7]

def calc(x):
    a=x[0]
    b=x[1]
    llist=set()
    for c in range(9):
        for d in range(9):
            print(a,b,c,d)
            for e in range(9):
                for f in range(9):
                    for g in range(9):
                        for h in range(9):
                            for i in range(9):
                                for j in range(9):
                                    for k in range(9):
                                        matrix=[a,b,c,d,e,f,g,h,i,j,k]
                                        lan = 0
                                        for i in matrix:
                                            m=lan
                                            match i:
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
                                            if lan>=10000:
                                                lan=m
                                            else:
                                                llist.add(lan)
    return llist


def calc2(a):
    llist=set()
    for k in range(9):
        print(a,k)
        matrix=[a,k]
        lan = 0
        for i in matrix:
            m=lan
            match i:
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
            if lan>=10000:
                lan=m
            else:
                llist.add(lan)
    return llist

def run():
    inp=[]
    for a in range(9):
        for b in range(9):
            inp.append([a,b])
    print(inp)
    with concurrent.futures.ProcessPoolExecutor(max_workers=5) as ex:
        res = list(ex.map(calc, inp))  # Parallel execution
    return res

if __name__ == '__main__':
    #print('-------',calc2(1))

    out = run()
    #print(out)
    merged = set().union(*out)
    print(sum(list(merged)))
    os.system('afplay /System/Library/Sounds/Blow.aiff')


#exit(8)
#print(sum(list(llist))) # 19034 2: 40859409 too low 41338948

