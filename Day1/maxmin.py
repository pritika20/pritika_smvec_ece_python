a=int(input("Enter the number:"))
max=0
min=9
if a==0:
    max=0
    min=0
while a>0:
    digit=a%10

    if digit>max:
        max=digit
    if digit<min:
        min=digit

    a//=10

print("Max=",max)
print("Min=",min)
    
