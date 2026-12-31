# Find the duplicate values
# arr=[10,20,30,40,10,20,30,60]
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]==arr[j]:
#             print(arr[i])
    
    
    
# frequency counter
# arr=[1,2,3,4,5,1,3,4]
# freq={}
# for i in range (len(arr)):
#    if i in freq:
#        freq[i]+=1
#    else:
#        freq[i]=1
# print(freq)



# buy and selling of stock
prices=[7,1,5,3,6,4]
min_price=prices[0]
profit=0
for i in range(1,len(prices)):
    if prices[i]<min_price:
        min_price=prices[i]
    current_profit=prices[i]-min_price
    if current_profit>profit:
        profit=current_profit
print(profit)
    
    
