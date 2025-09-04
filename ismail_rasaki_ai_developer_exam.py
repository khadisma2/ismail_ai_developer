#  Q1 Solution
num1 = float(input("Enter first number: "))
operator =  input("Enter operation (+, -, *, /): ")
num2 = float(input("Enter second number: "))

def calculator(num1, num2):
    if operator == "+":
      result = num1 + num2
      return result
    elif operator == "_":
      result = num1 + num2
      return result
    elif operator == "*":
      result = num1 + num2
      return result
    elif operator == "/":
      result = num1 + num2
      return result
    if num2 != 0:
       result = num1 / num2
    else:
      print("Cannot divide by zero")
print(f"Answer is =: {(calculator(num1, num2))}")



#  Q2 Solution
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")
    if user_input == "exit":
        print("Thank you and see you soon")
        break     

# convert to integer
    num = int(user_input)   

    if num % 2 == 0:
        print("The number is even")
    else:
        print("The number is odd")


# Q3 Solution
while True:
    age = input("Enter your age (or type exit to quit): ")
    if age.lower() == "exit":
        print("Thank you for your patronage")
        break

    try:
        age_num = int(age)
        if age_num >= 18:
            print("You are quailified to vote")
        else:
            print("You are not qualified to vote")
    except:
        print("Try again later")




