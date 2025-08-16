# Q18 - Question for user authentication
# Use Decorator Write code

def decor(func):
    def inner():

        Name = input("Enter Your Name : ")
        UserId=input("Enter the User ID for Login : ")
        PassID=input("Enter the Password for Login : ")
        user="root"
        pass1="121212"
        if UserId == user:
            if PassID == pass1:
                print("\n" + f"You Have Successfully login {Name}")
                func()
                print(f"You Have Successfully Logout {Name}")
            else:
                print("You have wrong Pass ID " + "\n" + "Please Enter the Correct Password")

        else:
            print("\n"+"You have wrong user ID " +"\n" + "Please Enter the Correct User ID")


    return inner


@decor
def show():
    k= 1412233.90
    print(f"Your Account Balance is {k} INR in Indian Currency")

show()