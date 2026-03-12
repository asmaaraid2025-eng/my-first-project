count={}
s=input('any string:')
for i in s:
    if i in count:
     count[i]+=1
    else:
     count[i]=1

count_char=count.items()
for char,counts in count_char:
    print(f'\n{char} -> {counts}')