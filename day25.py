# s="Hello"
# rev=""
# for i in s:
#     rev=i+rev
# print(rev)

# # remove the special characters

# a=Ravi@sch123#
# result=""
# for i in a:
#  if i.isalnum():
#     result=result+i
#     print(result)
        
        
# a = "Ravi@sch123#"

# result = ""

# for i in a:
#     if i.isalnum():
#         result = result + i

# print(result)


#palindrome 

# a=input("enter the string: ")
# rev=""
# for i in a:
#     rev=i+rev
#     if a==rev:
#         print("palindrome")
#     else:
#       print("not a palindrome")
      
#frequency counter

# a=input("enter the string:")
# freq={}
# for i in a:
#     if i in freq:
#         freq[i]+=1
#     else:
#         freq[i]=1
# print(freq)


#write a program to remove the duplicates

a=input("enter the string:")
result=""
for i in a:
    if i not in result:
        result=result+i
print(result)