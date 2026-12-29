#find the largest element in the array
# arr=[22,13,45,89,56,45]
# largest=arr[0]
# for i in arr:
#     if i>largest:
#         largest=i
# print(largest)


#find the smallest number in the array
# arr=[22,13,45,89,56,45]
# smallest=arr[0]
# for i in arr:
#     if i<smallest:
#         smallest=i
# print(smallest)


#find out the second largest num in array

# arr = [22, 13, 45, 89, 56, 45]
# largest = arr[0]
# second = arr[0]
# for i in arr:
#     if i > largest:
#         second = largest
#         largest = i
#     elif i > second and i != largest:
#         second = i

# print("Second largest number:", second)

#reverse a a array without using rev function

# arr = [22, 13, 45, 89, 56, 45]
# rev = []

# for i in range(len(arr)-1, -1, -1):
#     rev.append(arr[i])

# print("Reversed array:", rev)


# arr = [22, 13, 45, 89, 56, 45]
# rev = []
# for i in arr:
#     rev=[i]+rev
# print(rev)


#find the element equal to the target
arr=[10,20,30,40,50]
target=30
for i in arr:
    if i==target:
        print("element found:",i)
        break
