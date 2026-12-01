a=int(input("Enter the number:"))
temp=a
digits=len(str(a))  
sum=0
while a >0:
    digit=a%10
    sum+=digit**digits
    a//=10
    
if temp == sum:
    print("Armstrong Number")
else:
    print("Not an armstrong number")      
