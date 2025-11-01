print("Speed limit")
speed=int(input("What speed are you currently driving?"))
age=int(input("How old are you?"))
fineprice=300

if speed >65  and age>21:
    print("You are getting a ticket")
    print(f"you are getting a {fineprice} dollar ticket")
elif speed>65 and age<21:
    print("You will not get a ticket")
else:
    print("Keep driving safely")


