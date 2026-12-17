# n=5
# for i in range(n):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()
    
    
    
# n=5
# num=1
# for i in range(n):
#     for j in range(i):
#         print(num,end="*")
#         num=num+1
#     print()


# n=15
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)
        
# n=10
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)



n=8
sum=0
for i in range(1,n):
    if n%i==0:
        sum=sum+i
if n==sum:
    print("perfect number")
else:
    print("not a perfect number")

