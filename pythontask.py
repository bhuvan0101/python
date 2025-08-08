##a=[1,2,3]
##if a:
##    print("not empty")
##else:
##    print("empty")

##
##class human:
##    def man(self):
##        print("The man name alpha")
##obj=human()
##obj.man()
##print(obj.__class__.__name__)


##a=input("enter yes/no")
##while True:
##    if a=="no":
##        print("loop stop")
##        break
##    elif a=="yes":
##        print("loop is running")
##        a=input("enter yes/no")
##else:
##    print("do you want to continue(yes/no)")
##
class contact:
    def __init__(self):
        self.contacts={}
    def add_contact(self):
        for i in range(2):   
            name = input("Enter the contact name: ")
            if name in self.contacts:
                print("Contact already exists.")
            else:
                mobile = input("Enter the mobile number: ")
                email = input("Enter the email address: ")
                self.contacts[name] = {
                    "mobile": mobile,
                    "email": email
                }
                print(f"contact {name} added successfully")
    def view_contact(self):
        if not self.contacts:
            print("No contacts in the contact list.")
        else:
            for name in self.contacts.items():
                print(f"Name: {name}")
##                print(f"  Mobile: {self.contacts[name]}")
##                print(f"  Email : {self.contacts[name]}")

    def delete_contact(self):
        name=input("enter the name")
        if name in self.contacts:
            del self.contacts[name]
            print(f"contact{name} deleted successfully")
        else:
            print("no contact found")
    def search_contact(self):
         name=input("enter the name")
         if name in self.contacts:
             for name in self.contacts.items():
                 print(f"Name: {name}")
         else:
             print("no contact found")
def main():
    obj=contact()
    while True:
        print("contact")
        print("add_contact")
        print("view_contact")
        print("delete_contact")
        print("search_contact")
        print("exiting")
        choice = input("enter your choice :")
        
        if choice == "1":
            obj.add_contact()
        elif choice == "2":
            obj.view_contact()
        elif choice == "3":
            obj.delete_contact()
        elif choice == "4":
            obj.search_contact()
        elif choice == "5":    
            print("exiting the library")
            break
        else:
            print("Invalid choice. Please try again.")
main()






##a=[1,2,3,"a","b","4","hello","hi",5.5,True,False,2.5,10.5]
##strings=[]
##number=[]
##boolens=[]
##floats=[]
##for i in a:
##    if type(i)==str:
##        strings=strings+ [i]
##    elif type(i)==bool:
##         boolens=boolens+ [i]
##    elif type(i)==float:
##         floats=floats+ [i]
##    else:
##        number=number+[i]
##
##print("strings",strings)
##print("boolens",boolens)
##print("floats",floats)
##print("number",number)

##def add_contact():
##    name=input("enter the name")
##    mobile_no=int("enter the mobile no")
##    emailO=input("enter the Email")
##    
##
##

































































##
##a=[1,2,3,"a","b","4","hello","hi",5.5,True,False,2.5,10.5]
##strings=[]
##number=[]
##boolens=[]
##floats=[]
##for i in a:
##    if type(i) is str:
##        strings=strings+ [i]
##    elif type(i) is bool:
##         boolens=boolens+ [i]
##    elif type(i) is float:
##         floats=floats+ [i]
##    else:
##        number=number+[i]
##
##print("strings",strings)
##print("boolens",boolens)
##print("floats",floats)
##print("number",number)











































##a=[1,2,3,"a","b","4","hello","hi",5.5,True,False,2.5,10.5]
##strings=[]
##number=[]
##boolens=[]
##floats=[]
##for i in a:
##    if type(i)==str:
##        strings.append(i)
##    elif type(i)==bool:
##         boolens.append(i)
##    elif type(i)==float:
##         floats.append(i)
##    else:
##        number.append(i)
##
##print("strings",strings)
##print("boolens",boolens)
##print("floats",floats)
##print("number",number)






























         
         




