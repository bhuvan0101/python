##import datetime
##x=datetime.datetime.now()
##print(x.year)
##print(x.month)
##print(x.strftime("%A"))
####print(x.strftime("%a"))
##import datetime
##



import datetime
month=int(input("enter the month"))
days=int(input("enter the day"))
today = datetime.date.today()
birthday = datetime.date(today.year,month,days)

if today > birthday:
    birthday = datetime.date(today.year+1,month,days)

days_left = (birthday - today).days

print("Today's date:", today)
print("Next birthday: January 1")
print("Days until next birthday:", days_left)
