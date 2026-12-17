a=int(input("Enter the number to check if it is a palindrome: "))
rev,rem=0,0
temp=a
while a>0:
    rem=a%10
    rev=(rev*10)+rem
    a=a//10
if(temp==rev):
    print(temp,"is a palindrome number")
else:
    print(temp,"is not a palindrome number")