# ------------Level 1 (Basic Logic)

# 1️⃣ Positive / Negative Number
# Program likho jo check kare number positive, negative ya zero hai.
# num = int(input("Enter Number : "))

# if num>0:
#     print("Positive Number")
# elif num==0:
#     print("Zero")
# else:
#     print("Nagative Number")

# 2️⃣ Largest of Two Numbers
# User se 2 numbers lo aur batao kaunsa bada hai.
# num1 = int(input("Enter Number 1 : "))
# num2 = int(input("Enter Number 2 : "))

# if num1>num2:
#     print(num1 , " is Largest")
# else:
#     print(num2, " is Largest")

# 3️⃣ Largest of Three Numbers
# 3 numbers me se largest number print karo.
# num1 = int(input("Enter Number 1 : "))
# num2 = int(input("Enter Number 2 : "))
# num3 = int(input("Enter Number 3 : "))

# if num1>num2:
#     print(num1 , " is Largest")
# elif num2>num3:
#     print(num2, " is Largest")
# else:
#     print(num3 , " is Largest")


# 5️⃣ Sum of First N Numbers
# User se number lo aur 1 se N tak ka sum nikalo.
num = int(input("Enter Number : "))
sum = 0
for i in range(1,num+1):
    sum=sum+i
print(sum)