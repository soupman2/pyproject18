print("drivers licence registration")
try:
    age=int(input("Enter your age: "))
    evenodd=age%2
    if evenodd==1:
        print("age is odd number")
    else:
        print("age is even number")

    if age<18:
        raise NameError
    elif age == str or age==float:
        raise ValueError
    else:
        print("you are allowed to register")
except NameError:
    print("you are underage for drivers licence registration")
except ValueError:
    print("error occured, please type your age in integers.")
finally:
    print("thank you for using")
