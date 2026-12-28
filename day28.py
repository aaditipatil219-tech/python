# #replace the vowels with star
# s="programming"
# result=""
# for i in range (len(s)):
#        if s[i]=='a' or s[i]=='e' or s[i]=='i' or s[i]=='o' or s[i]=='u':
#            result=result+"*"
#        else:
#            result=result+s[i]
# print(result)


s=input("enter a string")
v=""
for i in s:
    if i in 'aeiou':
        v=i+v
result=""
j=0
for i in s:
    if i in "aeiou":
        result=result+v[j]
        j=j+1
    else:
        result=result+i
print(result)
                    