x=int(input("Enter the number:"))
y=int(input("Enter the number:"))

while y!=0:
    x,y=y , x%y
gcd=x
print("GCD:",x)
print(("False","True")[x==1])
