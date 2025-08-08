 
import calendar
##print(calendar.calendar(2025))
##print(calendar.calendar(2026))
##print(calendar.month(2025,1))





##month=calendar.monthcalendar(2025,5)
##for week in month:
##    print(week)
##print(month)




##print("this is the third week :",month[2])




##year=int(input("enter your year"))
##print(calendar.isleap(2000,2025))



##if calendar.isleap():
##    print("leap year")
##    print(calendar.calendar(2025))
##else:
##    print("not leap year")



##for i in range(2000,2025):
##    if calendar.isleap(i):
##        print(i)

count=0
for year in range(2000,2025):
    if calendar.isleap(year):
        count+=1
        print(count,year)
##print(calendar.leapdays(2000,2025))
        
