a=[1,2,3,4,5,6,7,8]
i=0
while i < len(a)-1:
    a[i],a[i+1]=a[i+1],a[i]
    i+=2
print("Swapped list:",a)
