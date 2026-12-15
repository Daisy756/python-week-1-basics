# print("this thing finally works") # pints output
# print("Daisy Diosdado") # prints otput
# # Variable = A container for a value (string , integer, float, boolean)
# #       A variable behaves as if it was the value it contains
# # variables -- way of containing data
# name = input("what is your first name") #this asks
# # for a string imput/ a word/ string of characters
# # input
# print("my first name is" + name)
# # the plus sign means I am adding a variable into the sentence.

# last_name = input("what is your last name?")
# my_last_name="your last name" #a syting variable
# # a string variable is identified by "" quotationmarks
# # a string variable is surrounded by double quotation ""
# # or single quotations ''
# #whichever one you use you must be consistent
# print("my first name is"+name+" my last name is"+last_name)
# # number varibles-- integers, floats
# # integer  - whole number 1, 2, 3, 4, 5
# # float is a decimal 3.14455
# prompt=int(input("what is your age?"))
# age = 24
# # print("my age is"+str(age))
# print(f'my age is {age}') # f string
# # type conversion is when we convert one type to another
# # type to another

# # boolean types
# # true or false
# sunnyOutside=True #/or False
# classInSession =True # / or false
# prompt1 = input ("is class in session?")
# prompt2 = input ("Is it sunny outside?")
# print(f'class is in session {classInSession}')
# print(f'sunny outside? {sunnyOutside}')
# # float input
# prompt3 = input ("what is the price of Bulls Tickets?")
# bullsTickets= 300.00
# print(f'the price of Bulls Tickets {bullsTickets}')
# # variables are containers that hold data
# # 3 types of variables
# # string == "" ''
# numbers == integers, floats (decimals)
# boolean True False
# decision statements
#### if and else statements
# isStudent= True #boolean statement
# print(f' the student is present {isStudent}')
# # f statement
# isSnowing = True
# print(f' is it snowing? {isSnowing}')
# isStudent = bool(input("are you a student?"))
# if isStudent ==True:
#     print(f"i am a student")
# else:
#     print("not a student" + str(isStudent))

# #math
# length=int(input("what is the length?"))
# width=int(input("what is the width?"))
# area= length*width
# print(f'the area is {area}')

# firstNum = 1
# secondNum = 2
# thirdNum = 3
# #addition
# print(firstNum+secondNum)
# #subtraction
# print(firstNum-secondNum)
# # multiplication
# print(firstNum*thirdNum)
# #division
# print(firstNum/secondNum)
# # modulus means remainder of number
# print(secondNum % firstNum)

#ask for all of these
item=(input("what is the item?"))
price=float(input("what is the price?"))
quantity=int(input("what is the quantity?"))
total=price*quantity
print(f'the total cost of {quantity} {item}(s) is ${total:.2f}')

#you print the quantity and price
# you print the total
# git add .
# git commit -m "math"
# git push orgin