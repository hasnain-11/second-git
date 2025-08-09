b = [1,2,4,5,6]

a = ['apple', 'banana', 'cherry']
for x in a:
    print(x)
    
    
numbers = []


for x in range(0,1001):
    numbers.append(x)
    
    
print(numbers)





def check_if_palindrome(text):
    if text==text[::-1]:
        print(text," is palindrom")
    else:
        print(text," is not a palindrome")
        
        
check_if_palindrome("temet")



a = 1
b = 2

c=a
a=b 
b=c

print(a,b)


a,b = 0,1

for i in range(10):
    print(a)
    a,b = b,a+b
    



def factorial(n):

    if n==1 or n==0:
        return 1
    else:
        return n * factorial(n-1)
    
    
answer = factorial(5)
print(answer)


num = [1,2,3,4,5]
def even ():
    for x in num:
        if(x%2 ==0):
            print(x,"ljldhfljdskljflkjsakldjf")
    
    
    
    
# end def


even()


person = {
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com",
    "address": {
        "street": "123 Main St",
        "city": "Wonderland",
        "zip": "12345"
    },
    "hobbies": ["reading", "cycling", "chess"]
}

    
    
