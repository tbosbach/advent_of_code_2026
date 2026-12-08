with open('input.txt') as file:
	list = {}
	while line := file.readline():
		print(line.rstrip())
		if (line.rstrip() in list):
			list[line.rstrip()]+=1
		else:
			list[line.rstrip()]=1

print(list)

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
