'''
a=int(input('Enter the number whose table you want to print: '))
for i in range(1,11):
    print(a,'x',i,'=',a*i)


a=int(input('Enter the value of a: '))
b=int(input('Enter the value of b: '))
a,b=b,a
print("\nAfter swapping the value of a and b")
print('The value of a is: ',a)
print('The value of b is: ',b)


a=int(input('Enter the value of a: '))
b=int(input('Enter the value of b: '))
c=int(input('Enter the value of c: '))
if a>b and a>c:
    print('The greatest number is a:',a)
elif b>a and b>c:
    print('The greatest number is b:',b)
else:
    print('The greatest number is c:',c)


c=int(input("Enter the Celcius value: "))
f=(c*9/5)+32
print("The Fahrenheit value is: ",f)

f=int(input("Enter the Fahrenheit value: "))
c=(f-32)*5/9
print("The celcius value is: ",c)


text=' Hello World'
vowels=['a','e','i','o','u']
res=[]
count=0
text=text.lower()
for i in text:
    if i in vowels and i not in res:
        res.append(i)
        count+=1
print("The number of vowels : ",count)
print("The vowels are: ",res)


num_list=[34,45,90,55,80,12]
div=[]
for num in num_list:
    if num%5==0:
        div.append(num)
print("Numbers divisible by 5 are ",div)


num_list=[34,45,45]
uni=list(set(num_list))
print(uni)



# Program for the leap year
year=int(input("Enter the year: "))
if year%4==0 and year%100!=0 or year%400==0:
    print(year,"is a leap year")
else:
    print("Not a leap year")


for i in range(0,5):
    for j in range(0,i+1):
        print(j,end=" ")
    print(" ")
    print(" ")


num=int(input("Enter the number: "))
digit, rev_num=0,0
while  num!=0:
    digit=num%10
    num=num//10
    rev_num=rev_num*10+digit 
print(rev_num) 


num=int(input("Enter the number: "))
numb=num
digit, rev_num=0,0
while  num!=0:
    digit=num%10
    num=num//10
    rev_num=rev_num*10+digit 
if rev_num==numb:
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")  


sum=0
num=int(input("enter the number "))
for i in range(1,num+1):
    sum+=i
print("SUM :",sum)


num=[]
limit=int(input("Enter the limit"))
for i in range(limit):
    n=int(input("Enter the numbers "))
    num.append(n)
print(num)
smallest=num[0]
for i in num:
    if i<smallest:
        smallest=i
print("Smallest num: ",smallest)


nums=[12,34,45,23,12,78,99]
odd=[]
even=[]
for i in nums:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Number of Even Numbers: ",len(even))
print("Number of Odd Numbers:", len(odd))


def addition(a,b): 
    return a+b
def subtraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
   return a/b

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
print("Addition: ",addition(a,b))
print("Subtraction: ",subtraction(a,b))
print("Multiplication: ",multiplication(a,b))
print("Division: ",division(a,b))


def temp_conversion(c):
    f=(c*9/5)+32
    return f

c=int(input("Enter the celcius value: "))
print(temp_conversion(c))


def area_circle(rad):
    area=3.14*rad*rad
    return area

rad=int(input("Enter the radius "))
print(" area is: ",area_circle(rad))


def sim(p,r,t):
    si=(p*r*t)/100
    return si

p=1000
r=5
t=2
print("Simple Interest is: ",sim(p,r,t))

coun={
    'India':'Delhi',
    'Russia':'Moscow'
    'USA':'New York',
    'England':'London',
    'Sri lanka':'Columbia',
}
'''

student_dict={
    'Aditi':90,
    'Shravani':89,
    'Ram':80,
    'Riddhi':70
}

def getMarks(student_dict,name):
    marks=student_dict.get(name)
    print("Marks ",marks)

getMarks(student_dict,'Aditi')