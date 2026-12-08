dist='roygbvroygbv'

lastchar='r'
sumdist=0
with open('input.txt') as file:
    list = {}
    while line := file.readline():
        print(line.rstrip())
        for char in line.rstrip():
            if (char in list):
                list[char]+=1
            else:
                list[char]=1
            lastindex = dist.index(lastchar)
            print(lastindex)
            print (char)
            index = dist.index(char,lastindex+1)
            print (index)
            print (index-lastindex)
            sumdist+=(index-lastindex)
            print ('----------')
            lastchar=char
        print(sumdist) # 3798

print(list)
print(dist)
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
