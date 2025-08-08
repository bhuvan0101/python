##string=input("enter the word")
##print(string[: :-1])
##
##
##x=[1,2,3,4,5,6,7,8,9]
##even=0
##odd=0
##for i in x:
##    if i%2==0:
##        even+=1
##    else:
##        odd+=1
##
##print("odd number",odd)
##print("even number",even)
##
##
##
##unit=int(input("Enter the unit"))
##sun=0
##if (unit>0):
##    if(unit>1) and (unit<=100):
##        sun=unit*0.10
##        print(sun)
##    elif(unit>101) and (unit<200):
##        sun=unit*0.15
##        print(sun)
##    elif(unit>200) and (unit<300):
##        sun=unit*0.20
##        print(sun)
##else:
##    print("invalid")
##
##
##
##day=input(" enter the days")
##if(day=="monday"or day=="tuesday"or day=="wednesday"or day=="thursday"or day=="friday")
####print(weekday)
##
##
##
##class contact:
##    def __init__(self):
##        self.contacts={}
##    def add_contact(self):
##        for i in range(2):   
##            name = input("Enter the contact name: ")
##            if name in self.contacts:
##                print("Contact already exists.")
##            else:
##                details = ['mobile', 'email']
##                self.contacts[name] = {detail: input(f"Enter the {detail}: ") for detail in details}
##            print(f"Contact '{name}' added successfully.")
##    def view_contact(self):
##        if not self.contacts:
##            print("No contacts in the contact list.")
##        else:
##            for name in self.contacts.items():
##                print(f"Name: {name}")
####                print(f"  Mobile: {self.contacts[name]}")
####                print(f"  Email : {self.contacts[name]}")
##
##    def delete_contact(self):
##        name=input("enter the name")
##        if name in self.contacts:
##            del self.contacts[name]
##            print(f"contact{name} deleted successfully")
##        else:
##            print("no contact found")
##    def search_contact(self):
##         name=input("enter the name")
##         if name in self.contacts:
##             for name in self.contacts.items():
##                 print(f"Name: {name}")
##         else:
##             print("no contact found")
##def main():
##    obj=contact()
##    while True:
##        print("contact")
##        print("add_contact")
##        print("view_contact")
##        print("delete_contact")
##        print("search_contact")
##        print("exiting")
##        choice = input("enter your choice :")
##        
##        if choice == "1":
##            obj.add_contact()
##        elif choice == "2":
##            obj.view_contact()
##        elif choice == "3":
##            obj.delete_contact()
##        elif choice == "4":
##            obj.search_contact()
##        elif choice == "5":    
##            print("exiting the library")
##            break
##        else:
##            print("Invalid choice. Please try again.")
##main()
##
##
##
##








##
##import random
##def random_number():
##    user=int(input("enter the number"))
##    number=random.randint(1,100)
##    if number % 2==0:
##        print("odd number")
##    else:
##        print("even number")
##random_number()
##
##
##
##        
##def dice():
##    while True:
##      print("1.roll the dice    2.To exit ")
##      user = int(input("what you want to do: "))
##      if user==1:
##        number = random.randint(1,6)
##        print(number)
##      else:
##          print("exit")
##          break
##dice()
##
##
##
##import random
##def toss():
##    head=0
##    tail=0
##    for i in range(100):
##        if random.choice(["head","tail"])=="head":
##            head+=1
##            print("head",head)
##        else:
##            tail+=1
##            print("tail",tail)
##    print(f"head: {head},tail: {tail}")
##    if tail==head:
##        print("head and tail are equal ")
##    elif tail>=head:
##        print("tail greater than head")
##    elif tail<=head:
##        print("tail lesser than head")
##toss()


##
##import random
##def length():
##    length=int(input("enter the length"))
##    letter="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
##    number="0123456789"
##    symbols="!@#$%^&*()<>?/|\~"
##
##    a=letter+number+symbols
##    password=""
##    for i in range(length):
##        password=password+random.choice(a)
##    print(password)
##
##length()
##
##
##
##
##
##def lottery():
##    lottery_number=random.sample(range(1,50),3)
##    print("lottery_number",lottery_number)
##lottery()



#################################################################################



##
##
##import random
##def random_number():
##    user=int(input("enter the number"))
##    number=random.randint(1,100)
##    if number % 2==0:
##        print("odd number")
##    else:
##        print("even number")       
##def dice():
##    while True:
##      print("1.roll the dice    2.To exit ")
##      user = int(input("what you want to do: "))
##      if user==1:
##        number = random.randint(1,6)
##        print(number)
##      else:
##          print("exit")
##          break
##def toss():
##    head=0
##    tail=0
##    for i in range(100):
##        if random.choice(["head","tail"])=="head":
##            head+=1
##            print("head",head)
##        else:
##            tail+=1
##            print("tail",tail)
##    print(f"head: {head},tail: {tail}")
##    if tail==head:
##        print("head and tail are equal ")
##    elif tail>=head:
##        print("tail greater than head")
##    elif tail<=head:
##        print("tail lesser than head")
##def length():
##    length=int(input("enter the length"))
##    letter="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
##    number="0123456789"
##    symbols="!@#$%^&*()<>?/|~"
##    a=letter+number+symbols
##    password=""
##    for i in range(length):
##        password=password+random.choice(a)
##    print(password)
##def lottery():
##    lottery_number=random.sample(range(1,50),3)
##    print("lottery_number",lottery_number)
##def main():
##    while True:
##        print("sample_code")
##        print("random_number")
##        print("dice")
##        print("toss")
##        print("length")
##        print("lottery")
##        print("exit")
##        choice=int(input("enter the choice"))
##        if choice==1:
##            random_number()
##        elif choice==2:
##            dice()
##        elif choice==3:
##            toss()
##        elif choice==4:
##            length()
##        elif choice==5:
##            lottery()
##        else:
##            print("exit")
##            break
##
##main()




##import threading
##import time
##def fun(name):
##    for i in range(5):
##        print(name,i)
##        time.sleep(1)
##t1=threading.Thread(target=fun,args=("thread1",))
##t2=threading.Thread(target=fun,args=("thread2",))
##t1.start()
##t2.start()





class A:
    def abc(self,name,age):
        self.name=name
        self.age=age 
obj=A()
obj.abc("bhhu",1)
print(obj.name)


















































