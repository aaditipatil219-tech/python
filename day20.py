# print('Secure connection has been established to bank server')

# try:
#     P=int(input('Enter your principal amount: '))
#     t=int(input('Enter the duration'))
#     r=10
#     si=(P*t*r)/100
#     print('Simple interest is:',si)
# except:
#     print('please provide a numerical value')
#     print('Secure connection has been closed to bank server')
    
    
    
    
print('Execution started normally')
Lst=[10,20,30,40,50]
d={1:'c',2:'c++',3:'java',4:'python'}
try:
    r=int(input('Enter a rank of language: '))
    print(d[r])
    num=int(input('Enter the index of numerator:'))
    den=int(input('Enter the index of denominator:'))
    print(Lst[num]/Lst[den])
except KeyError:
    print('key does not exist in dictionary')
except IndexError:
    print('index is out of bounds')
except ZeroDivisionError:
    print('denominator cannot be zero')
except:
    print('some other error has occurred')
    print('Execution completed normally')