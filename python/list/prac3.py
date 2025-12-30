
lst=[]
for i in range(10):
    lst.append(i**2)
print(lst)

print([x**2 for x in range(10)])
print([x for x in range(10) if x%2==0])


lst1=[1,2,3,4,5,6]
lst2=["a","b","c","d","e"]
pair=[[i,j] for i in lst1 for j in lst2]
print(pair)