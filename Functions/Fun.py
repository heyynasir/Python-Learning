# def add(a,b):
#     return a+b

# print(add(10,20))

#  Function Syntax
def greet():
    print("Hello World!")
# greet()

# -------parameterised function-------
# def hey(name):
#     print("Hello" , name)

# hey("Nasir")
# hey("Rohit")

# ------multiple parameters function----------
def add(a,b):
    print(a+b)

# add(20,40)

# ---with return keyword
def mul(a,b):
    return a*b

result = mul(10,5)
# print(result)

# --------default argument---------
def hey(name="Nasir"):
    print("Hello" , name)

# hey()
# hey("Sushh")

# ------lambda function--------
square = lambda n : n*n
# print(square(10))

add = lambda a,b: a+b
# print(add(10,60))
# --------Factorial with recursion-----------
# n = int(input("Enter Num :"))
# def fact(n):
#     if n==1:
#         return 1
#     return n*fact(n-1)

# print(fact(n))

# fibbonoci series

def fib(n):
    if n<=1:
        return n
    return fib(n-1) + fib(n-2)

# print(fib(6))

# ------Calculater using function ✅---------
def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div1(a,b):
    return a/b

def div2(a,b):
    return a//b

def modulos(a,b):
    return a%b

# print(add(10,20))
# print(sub(10,20))
# print(mul(10,20))
# print(div1(10,20))
# print(div2(10,20))
# print(modulos(10,20))


# ----Factorial  without recursion
def fact(n):
    result = 1
    for i in range(1,n+1):
        result = result*i

    return result

print(fact(5))
# -----Factorial with recursion
def fact2(n):
    if n==1:
        return 1
    return n*fact(n-1)

print(fact2(5))