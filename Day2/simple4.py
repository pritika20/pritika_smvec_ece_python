n=int(input("Enter the number:"))
print(("Is not Leap year","Is a leap year")[n%400==0 or n%4==0 and n%100!=0])
