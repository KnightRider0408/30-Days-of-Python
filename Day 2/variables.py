#Day 2 of 30 Days of Python Programming 

''' Built-in Functions in Python
 such as the print(), float(), int(), type(), len(), _import_(), super(),..etc. '''

''' Keywords are the reserved words in the python that cannot be used as a variiable name or function name,
 such as the if, else, elif, for, while, break, continue, def, return, class, try, except, finally,..etc.   '''

'''Variables are the reserved memory locations to store values. Variables refers to a memory address in which data is stored. 
In python, variables are created when you assign a value to it.
Mnemonic Varibales are prefered in the python programming. For example, if we want to store the name of a person, we can use the variable name as "person_name" instead of "pn".
Python Devs use snake_case for variable names. For example, "person_name" is a valid variable name in python.''' 

''' Multiple variable can be assigned in a single line. For example, we can assign values to three variables in a single line as follows:
x, y, z = 10, 20, 30 '''


print ( " Day 2 of 30 Days of Python Programming ")

print("Variables in Python")
a,b,c,d=10,12,14,16
print("value of a is",a )

first_name = "Vikas"
last_name = "Prajapati"
print("My first name is",first_name)
print("My last name is", last_name)

full_name = first_name + " " + last_name
print("My full name is", full_name)

country = "India"
is_married = False
is_light_on= True

print("I am from", country)
print("Am I married?", is_married)
print("Is the light on?", is_light_on)


print(type(a))
print(type(first_name))
print(type(is_married))
print(type("India"))
print(type('abc'))

print(len(first_name))
# print(len(is_married))   --> It has TypeError: object of type 'bool' has no len() error because the len() function is not applicable to boolean values.
print(len("Vikas"))

# print(len(10.5))

print(len(first_name)==len(last_name))

num1,num2 = 5,4

total = num1+ num2
diff = num1-num2
product= num1*num2
division = num1/num2
remainder = num1%num2
floor_division = num1//num2 
exp = num1**num2
print(total,diff,product,division,remainder,floor_division,exp)

r = 30
area_of_circle = 3.14*r**2
circumference_of_circle = 2*3.14*r
print("Area of circle is", area_of_circle)
print("Circumference of circle is", circumference_of_circle)
r = input("Enter the radius of circle: ")
area_of_circle = 3.14*int(r)**2
circumference_of_circle = 2*3.14*int(r)
print("Area of circle is", area_of_circle)
print("Circumference of circle is", circumference_of_circle)

first_name = input("Enter your First Name:")
last_name = input("Enter your last Name:")
print("Your full name is", first_name + " " + last_name)
