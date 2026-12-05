n = str(input())
total = len(n)
summary = 0
i = 0

while len(n)>0:
    summary+= int(n[i])
    i+=1
    total -=1


w_list = []
w1, w2, w3 = input().append(w_list)


for i, el in enumerate(w_list, start=1):
    print (i, el)

row = str(input())
i = len(str)
while i > 0:
    for index, el in enumerate(row.split()):
        if len(el) < 3:
            continue
        print (index, el)
    i-=1












