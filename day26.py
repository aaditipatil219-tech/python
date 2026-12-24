#write a pgm for first non repeating character

# s=input("enter the string:")
# for i in s:
#     if s.count(i)==1:
#         print(i)
#         break
# else:
#     print("no non-repeating character found")
    
    
    #find the longest word in sentence
    
sentence=input("enter the sentence:")
words=sentence.split()
longest_word=""
for word in words:
    if len(word)>len(longest_word):
        longest_word=word
print("the longest word is:", longest_word)


##Anagram 
