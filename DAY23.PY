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



# n=8
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum=sum+i
# if n==sum:
#     print("perfect number")
# else:
#     print("not a perfect number")


# import numpy as np
# arr=np.array([1,2,3,4,5,6])
# for i in arr:
#     print(i)
    
    
# import numpy as np
# temperature=np.array([30,32,31,35,36,33,34])
# print("Average temperature",np.mean(temperature))
# print("Max temperature",np.max(temperature))
# print("Min temperature",np.min(temperature))
# print("hot days",temperature[temperature>33])


# import numpy as np
# sal=np.array([25000,30000,35000,40000,45000,50000])
# sal=sal+sal*0.1
# print("Average salary",np.mean(sal))
# print("old salary",sal)
# print("new salary",sal+sal*0.1)

#nditer
# import numpy as np
# arr=np.array([[1,2,3],[4,5,6]])
# for i in np.nditer(arr):
#     print(i)
    
    
    
import numpy as np

arr = np.array([[1,2,3],[4,5,6]])

count = 0

for i in np.nditer(arr):
    if i > 4:
        count += 1

print("Numbers greater than 4:", count)     