# #Q=  ACCEPT AN ENGLISH ALPHABET FROM UESR AND CHECK IF IT IS A CONSONANT OR VOWEL


# ch = input("enter an english alphabet: ")

# if ch.lower() in "aeiou" or "AEIOU":
#     print("it is a vowel")

# else:
#     print("it is a consonant")

# # #Q+ leap year or not 

# year = input("enter a year: ")

# if ((year % 4 == 0 and year %100 == 0) or (year %400 == 0)):
#    print("leap year")

# else:
#    print("not a leap year")

# # year = input("enter a year: ")

# # if year % 400 == 0:
# #     print("its a leap year")

# # elif year % 100 == 0:
# #     print("not a leap year")

# # elif year % 4 == 0:
# #     print("its a leap year")

# # else:
# #     print("not a leap year")

# #Q>2
# # name = input("enter your name: ")
# # hour = int(input("enter an hour: "))


# # if(hour >= 5 and hour <= 11):
# #     print(f"Good morning {name}")

# # elif(hour >= 12 and hour <= 16):
# #     print(f"Good Afternoon {name}")

# # elif(hour >= 17 and hour <= 20):
# #     print(f"Good evening {name}")

# # elif(hour >= 21 and hour <= 24):
# #     print(f"Good night {name}")

# # else:
# #     print("invalid hour")

#       #        (OR)
# name = input("enter your name: ")
# hour = int(input("enter an hour: "))

# if( hour < 0 or hour >23):
#     print("invalid hour")

# elif(hour >= 5 and hour <= 11):
#     print(f"Good morning {name}")


# elif(hour >= 12 and hour <= 16):
#     print(f"Good Afternoon {name}")

# elif(hour >= 17 and hour <= 20):
#     print(f"Good evening {name}")

# else:
#     print("good night")

# a = int(input("Enter 1st number: "))
# b = int(input("Enter 2nd number: "))
# c = int(input("Enter 3rd number: "))

# if a == b == c:
#     print("All are same")

# elif a >= b and a >= c:
#     print("A is greater")

# elif b >= a and b >= c:
#     print("B is greater")

# else:
#     print("c is greater") 

   #Q username or password
# username = input("enter username name: ")
# password = input("Enter valid password: ")

# if username == "priyanshu" and password == "12345":
#    print("Login successful")

# else:
#    print("Envalid username or password ")


   # 3(or)
# username = input("enter username name: ")
# password = input("Enter valid password: ")

# if username == "priyanshu" and password != "12345":
#    print("invalid username or Incorrect password ")

# elif username != "priyanshu" and password == "12345":
#    print("Envalid username or password ")

# else:
#     print("login successfully")



#Q.5  CREATE AN ATM WITHDRAWAL PROGRAM THAT CHECKS BALANCE AND WITHDRAWAL AMOUNT.


# balance = 10000
# amount = int(input("Enter withdrawal amount: "))

# if amount <= 0:
#     print("invalid amount")

# elif amount <= balance:
#    balance = balance - amount 
#    print("withdrawal successful")
#    print("remaining balance",balance)


# else:
#    print("influence balance")


# num1 = 20
# num2 = 30

# print(num1+num2)
# print(num1-num2)
# print(num1/num2)
# print(num1%num2)
# print(num1//num2)
# print(num1**num2)



## NESTED IF PROBLEM STATEMENT

#Q.1
# n = int(input("Enter a number: "))

# if n > 0:
#     if n % 2 == 0:
#         print("Even number")
#     else:
#         ("odd number")
# elif n == 0:
#     print('NO output')

# else:
#     print("Negative number") 


#Q.2      

# age = int(input('Enter your age: '))

# if age >= 18:
#     if age >=21:
#         print("person has a driving licence")
#     else:
#         print("person does not have driving licence")

# else:
#     print("person age is below 18")
           

# Q.3 

# username = input("Enter name: ")
# password = input("enter your password: ")

# if username == "priyanshu":
#     if password == "626740":
#         print("login successful")
#     else:
#         print("invalid username or password")
# else:
#     ("invalid username or password")

   # Q.4


# n = int(input("Enter a number: "))

# if n > 10:
#     if n > 50:
#         print("number is greater than 50")
#     else:
#         print("number is less than or equal to 50") 

# else:
#     print('number is out of range')

  # Q.5


# age = int(input("Enter your age: "))

# if age >= 18:
#    print("you are eligible for vote")

#    voter_id = input("do you have voter id? (yes/no): ")

#    if voter_id == "yes":
#        print("you can vote")
#    else:
#       print("you need a voter id")

# else:
#     print("you are not eligible for vote")


   # level 2 (INTERMEDIATE)

#Q.1 

# marks = int(input("ENter your marks: "))

# if marks >= 33 and marks <= 100:
#     if marks >= 60:
#         print("pass")
#         print("pass with first division")
#     else:
#         print("pass with good marks")

# elif marks >= 0 and marks < 33:
#     print("fail")

# elif marks > 100:
#     print("wrogn number")

# else:
#     print('Fail')


# Q.2
# ATM = input("enter your account holder name: ")
# pin = input("Enter your pin: ")

# if pin == "626740":

#     balance = int(input("Enter your balance: "))
#     if balance < 0:
#         print("insufficient balance")
#     elif balance > 0 and balance <= 10000:
#         print(" balance is sufficient for withdrawal")
#     else:
#         print("insufficient balance")

# else:
#     print("incorrect pin")
        
   # Q.3

# units = int(input("enter your units: "))

# if units > 100:
#     if units >= 300:
#         units = (300*5) + (units - 300)*7
#         print(units)
#     elif units >100 and units <300:
#         units = units *5
#         print(units)

# else:
#     print("free bill")

   #Q.4

# a = int(input("Enter first side: "))
# b = int(input("Enter 2nd side: "))
# c = int(input("Enter 3rd side: "))

# if a + b > c and a + c > b and b + c > a:
#     if a == b and a == c:
#         print("Equilateral triangle")
#     elif a == b or b == c or a == c:
#         print("isoscale triangle")
#     else:
#         print("scalene triangle")


#  Q.5

# amount = float(input("Enter shoping ammount: "))

# if amount > 1000:
#    discount = amount*10/100
#    if amount > 5000:
#         discount = amount*20/100

# else:
#       discount = 0

# final_amount = amount - discount

# print("Discount: ", discount)
# print("Final amount: ", final_amount)


# challenge question (hard)

#Q.1 
# employee = input("enter employee name: ")
# salary = float(input("enter your salary: "))

# if salary > 20000:
#     experience = int(input(" employee experience in years: "))
#     if experience >= 5:
#         print("employee is eligible for bonous")
#     else:
#         print("employee is not eligible fo4 bonus")
# else:
#     print("no bonous")



# Q. job interview selecction system
         # nested if
# marks = float(input("enter graduation score(CGPA): "))
# experience = int(input("enter experience in years: "))
# tech_score = int(input("enter your score: "))

# if marks >= 60:
#     if experience >= 2 and tech_score >= 60:
#         print("you are selected")

#     elif experience < 2 and tech_score >= 80:
#         print("you are selected")

#     else:
#         print('you are rejected')

# else:
#     print("you are rejected")


           #(OR)
      #using nested if

# marks = float(input("enter graduation score(CGPA): "))
# experience = int(input("enter experience in years: "))
# tech_score = int(input("enter your score: "))

# if tech_score >= 80:
#     if marks >= 60:
#         if experience < 2:                   # its not the right way to write a code 
#           print("you are selected")            because python works line by line
# else:
#    print("you are rejected")          

# if tech_score >= 60:
#    if marks >= 60:
#       if experience >=2:
#          print("you are selected ")
# else:
#   print("you are rejected")


    # (or)

# marks = float(input("enter graduation score(CGPA): "))
# experience = int(input("enter experience in years: "))
# tech_score = int(input("enter your score: "))

# if marks >= 60:
#     if experience >=2:
#         if tech_score>=60:
#             print("selected: reason 2 years+ experience and score is above 60")
#         else:
#             print("Rejected : did not meet the condition")

#     else:
#         if tech_score >= 80:
#             print("selected : reason is good tech score")
#         else:
#             print("Rejected low tech score")

# else:
#     print("Rejected : reason is low marks")
    

         
