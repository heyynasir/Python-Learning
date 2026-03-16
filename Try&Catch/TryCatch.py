# try:
#     num = int(input("Enter num : "))
#     print(10/num)
# except:
#     print("Error occured!!!")

try:
    num = int(input("Enter Number : "))
    print(10/num)
except ZeroDivisionError:
    print("value not should be zero!")
except ValueError:
    print("Please Enter Valid Number : ")