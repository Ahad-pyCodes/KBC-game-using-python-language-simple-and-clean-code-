player = {}

print("wellcome to KBC__:")
while True:
    print ("1. START ")
    print ("2. STOP")
    print ("3. NOO")

    choice = input("enter your chocie ")

    if choice == "1":
        print("\n----les go for a first question for 1000rs---- ")
    
    elif choice == "2":
        print("Game has been end ")
    
    elif choice =="3":
        print("not playing ")
    else:
        print("option not selected")
    break
if choice =="1":
    print("\n1---What language is best language for DS---")
    print("A. C++")
    print("B. JS")
    print("C. PYTHON")
    print("D. NONE")
    choice2=input("select your answar: ")
    if choice2=="c":
        print("---RIGHT ANSWAR YOU WIN 1000rs---")
    else:
        print("WRONG ANSWAR")

choice=input("C. continue - E. exit :")

if choice == "c":
    print("\nles go for a 2nd question ")
elif choice=="e":
    print("you exit the game and win 1000rs")
else:
    print("option not selected")

print("\n2---WHAT IS JUPYTER LAB---")
print("A. App")
print("B. Website")
print("C. Api")
print("D. none")
choice3=input("select your answar:")
if choice3=="a":
    print("---RIGHT ANSWAR YOU WIN 5000rs---")
else:
    print("WRONG ANSWAR")


choice=input("C. continue - E. exit :")

if choice == "c":
    print("\nles go for a 3rd question ")
elif choice=="e":
    print("you exit the game and win 5000rs")
else:
    print("option not selected")



print("\n---What is the output type of type(True)?---")
print("A. Int")
print("B. Bool")
print("C. Float")
print("D. Double")
choice4=input("select your answar:")
if choice4=="b":
    print("---RIGHT ANSWAR YOU WIN 20,000rs---")
else:
    print("WRONG ANSWAR")


choice=input("C. continue - E. exit :")

if choice == "c":
    print("les go for a 3rd question ")
elif choice=="e":
    print("you exit the game and win 20,000rs")
else:
    print("option not selected")