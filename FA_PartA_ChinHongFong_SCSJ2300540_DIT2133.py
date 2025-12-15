import datetime

today = datetime.datetime.now
print(today)


print("---Welcome to swimming pool membership system---")
name = input("please enter your name:")
age = int(input("please enter your age:"))

while True:
    print("---Membership Type---")
    print("1.adult")
    print("2.junior")
    print("3.senior")
    print("4.student")
    print("5.family")


    choice = int(input("please enter number 1 between 5"))
    if choice == ():
        break

    
    if age <12:
        print("Not eligible for menbership")
    elif age >12:
        print("standard menbership granted")
    elif age <60:
        print("standard menbership granted")
    else:
        print("Senior menbership granted")


    
    