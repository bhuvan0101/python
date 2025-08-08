##a="hello world"
##print(a[: :-1])


##
##a=("hello")
##if a==a[::-1]:
##    print( "is palindrome")
##else:
##    print("not palindrome")
##

##a="dad"
##for i in a:
##    if a==a[::-1]:
##        print(palindrome)
##    else:
##        print(not palindrome)
##a="dad"
##for i in a:
##    a.reverse(i)
##    print(i)
##print()


##a="hello"
##rev=""
##for i in a:
##    rev=i+rev
##        print(rev)
##        
##a=[1,2,3,4,5,6]
##rev=a[::-1]
##print(rev)
##
##list=[1,2,3,4,5,9]
##max=max(list)
##print("maximum", max)

##list=[1,2,3,4,5,6,7,8]
##min=min(list)
##print("minimum",min)
##
##
##a=[1,20,35,555,77,105]
##b=0
##for i in a:
##    for j in a:
##        if b<j:
##            b=j
##print(b)

#minimum

##a=[106,20,35,5,77,105,0]
##for i in a:
##    for j in a:
##        if i>j: #20>106 20>20 20>35 20>5 5>77 5>105 5>0
##            i=j
##print(i)
##
##
##a=[106,20,35,5,77,105,0]
##for i in a:
##    for j in a:
##        if i<j: #20>106 20>20 20>35 20>5 5>77 5>105 5>0
##            i=j
##print(i)

#maximum

##a=[106,20,35,5,77,105,0]
##for i in a:
##    for j in a:
##        if i<j: #20>106 20>20 20>35 20>5 5>77 5>105 5>0
##            i=j
##print(i)


##using map() to first letter capital and remove trailing space

a=["apple","orange","banana"]
def myfunc(a):
    a=a.strip()
    a=a.title()
    return a
myfunc=map(myfunc,a)
myfunc=list(myfunc)
print(myfunc)

####uppercase
##
##a=["apple","orange","banana"]
##def myfunc(a):
##    a=a.upper()
##    return a
##myfunc=map(myfunc,a)
##myfunc=list(myfunc)
##print(myfunc)
##
####length
##
##a=["apple","banana","orange"]
##def myfunc(a):
##    return a
##myfunc=map(len,a)
##myfunc=list(myfunc)
##print(myfunc)
##
####reverse
##
##a=["apple","banana","orange"]
##def myfunc(a):
##    return a
##myfunc=map(myfunc,a)
##myfunc=list(myfunc)
##print(myfunc)
##
###filter
##
##a=["hello","how","r","u"]
##def myfunc(a):
##    len(a)
##    return len(a)
##myfunc=filter(myfunc,a)
##myfunc=list(myfunc)
##print(myfunc)
##
###find positive number
##
##a=[1,2,3,4,5,6]
##def myfunc(a):
##    return a
##myfunc=filter(myfunc,a)
##myfunc=list(myfunc)
##print(myfunc)
##
##a="hello"
##for i in a:
##    asc=ord(i)
##    d=asc-32
##    print(chr(d))




  
























