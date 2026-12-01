a=int(input("Enter the number:"))
frequency = [0]*10
if a == 0:
    frequency[0]=1
while a>0:
    digit=a%10
    frequency[digit]+=1
    a//=10

for digit in range(10):
    if frequency[digit]>0:
        print(digit,":",frequency[digit])
