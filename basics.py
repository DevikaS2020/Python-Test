
''' 
# To Check whether the user is eligible to vote or not
age=int(input("Enter your Age: "))
c_age=int(input("Enter the Criteria Age: "))
if age>=c_age:
    print("Allowed to vote")
else:
    print("Not allowed to vote")

# Program to check whether the user can withdraw the amount or not
min_balance=2000
balance=8000
withdraw=int(input("Enter the amount to withdraw: "))
if balance-withdraw>=min_balance:
    balance=balance-withdraw
    print("Transaction Successful")
else:
    print("Transaction Failed")
print("Your Current Balance is: ",balance)




a=10
b=20
print("""
The available operations are:
1. Addition
2. Subtraction
3. Division
4. Multiplication
""")

op=int(input("Enter the operation you want to perform: "))
if op==1:
    print("The Addition of two numbers is: ",a+b)
elif op==2:
    print("The Subtraction of two numbers is: ",a-b)
elif op==3:
    print("The Division of two numbers is: ",a/b)
elif op==4:
    print("The Multiplication of two numbers is: ",a*b)
else:
    print("Invalid Operation")



balance=8000
print("""
1.Deposit
2.Withdraw
3.Check Balance
4.Exit
""")
op=int(input("Enter the operation you want to perform: "))
while True:
    if op==1:
        deposit=int(input("Enter the amount to deposit: "))
        balance=balance+deposit
        print("Transaction Successful")
        print("Your Current Balance is: ",balance)
        op=int(input("Enter the operation you want to perform: "))
    elif op==2:
        withdraw=int(input("Enter the amount to withdraw: "))
        balance=balance-withdraw
        print("Transaction Successful")
        print("Your Current Balance is: ",balance)
        op=int(input("Enter the operation you want to perform: "))
    elif op==3:
        print("Your Current Balance is: ",balance)
        op=int(input("Enter the operation you want to perform: "))
    elif op==4:
        break   
    else:
        print("Invalid Operation")


def deposit(balance, amount):
    balance=balance+amount
    print("Transaction Successful")
    print("Your Current Balance is: ",balance)
    return balance

def withdraw(balance, amount):
    if balance - amount >= 0:
        balance=balance-amount
        print("Transaction Successful")
        print("Your Current Balance is: ",balance)
        return balance
    else:
        print("Insufficient funds")
        print("Your Current Balance is: ",balance)
        return balance

while True:
    print("""
    1.Deposit
    2.Withdraw
    3.Check Balance
    4.Exit
    """)
    balance = 8000

    try:
        ch=int(input("Enter the operation you want to perform: "))

        if ch==1:
            amount=int(input("Enter the amount to deposit: "))
            balance=deposit(balance, amount)
            ch=int(input("Enter the operation you want to perform: "))
        elif ch==2:
            amount=int(input("Enter the amount to withdraw: "))
            balance=withdraw(balance, amount)
            ch=int(input("Enter the operation you want to perform: "))
        elif ch==3:
            print("Your Current Balance is: ",balance)
            ch=int(input("Enter the operation you want to perform: "))
        elif ch==4:
            break
        else:
            print("Invalid Operation")
            ch=int(input("Enter the operation you want to perform: "))

    except ValueError:
        print("Invalid input. Please enter a valid number.")


try:
    a=int(input("Enter the divisor number: "))
    result=100/a
    print("The result is: ",result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter a valid number.")
except NameError:
    print("Error: NameError occurred.")


sum=0
for i in range(10,21):
    if(i%2!=0):
        print(i)


employee=['neha','krish','priya','sneha','priyanka']
for i in employee:
    print(i)


student_dic={
    'roll_no':12,
    'name':'Shravani',
    'std': 9,
    'marks': 3
}

student_dic ['school']='Saraswati'
print(student_dic)

all_values=student_dic.values()
print(all_values)

all_keys=student_dic.keys()
print(all_keys)














employee={
    'emp_id': 101,
    'name':'Neha',
    'dept':'IT',
    'salary': 20000,
    'exp':2
}


employee['emp_joinDt']=2025

print(employee)

for i in employee.values():
    print(i)


for i in employee.keys():
    print(i)

print(employee['dept'])
'''





def deco(func):
    def wrapper():
        print('before')
        func()
        print('after')
    return wrapper

@deco
def greet():
    print("Hello World")
greet()