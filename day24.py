# n= int (input("enter the binary number"))
# sum=0
# i=0
# while n>0:
#     digit=n%10
#     sum=sum+digit*2**i
#     n=n//10
#     i=i+1
#     print(sum)

# n=int(input("enter the number"))
# temp=n
# sum=0
# power=len(str(temp))
# while temp>0:
#     digit=temp%10
#     sum=sum+digit**power
#     temp=temp//10
# if sum==n:
#     print("amstrong number")
# else:
#     print("not a amstrong number")
    
    
n=int(input("enter the number"))
temp=n
sum=0
while temp>0:
    digit=temp%10
    fact=1
    for i in range(1,digit+1):
        fact=fact*i
    sum=sum+fact
    temp=temp//10
if sum==n:
    print("strong number")
else:
    print("not a strong number")

    
