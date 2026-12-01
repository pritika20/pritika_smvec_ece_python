a=int(input("Enter the number:"))
b=""
while a>0:
    r=a%2
    b= str(r)+b
    a=a//2
print("Binary:",b)
    
    
