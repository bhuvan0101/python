####
######
######a=["apple","orange","banana"]
######def myfunc(a):
######    a=a.upper()
######    return a
######myfunc=map(myfunc,a)
######myfunc=list(myfunc)
######print(myfunc)
####
######a=["apple","banana","orange"]
######def myfunc(a):
######    return a
########myfunc=map(len,a)
######myfunc=list(myfunc)
######print(myfunc)
####
######a=["apple","banana","orange"]
######def myfunc(a):
######    return a
######myfunc=map(,a)
######print(myfunc)
####
######a=["hello","how","r","u"]
######c=[]
######for i in a:
######    b=0
######    for j in i:
######        b+=1
######    if b>3:
######        c.append(i)
######        print(c)
####
####
##a=["anu","ashwini","bhuvaesh","praveen","siva"]
##g=[]
##for i in a:
##    b=i[0]
##    c=ord(b)
##    d=c-32
##    print(d)
##    e=chr(d)
##    f=i.replace(b,e)
##    g.append(f)
##print(g)

####
##a=["anu","ashwini","bhuvanesh","praveen","siva"]
##b=0
##for i in a:
##    b=0
##    for j in i:
##        b+=1
##    print(i,b)


##for i in "hello":
##    print(i)
######
####

##def my_func(a):
##    my_func={value:key for key,value in a.item()}
##    return my_func
##a={'a':1,'b':2,'c':3}
##my_func=my_func(a)
##print("",a)
##print("my_func:",my_func)
##
##
a={'a':1,'b':2,'c':3}
def my_func(ad):
    my_func={value:key for key,value in ad.items()}
    return my_func
print(my_func(a))

##print("a",a)
##print("my_func",my_func)
##print(my_func)

##
##class sample:
##    a=10
##    b=20
##    c=30
##obj=sample()
##obj1=sample()
##obj.c=50
##obj.c=100
##print(obj.c,obj.b)
##print(obj1.c,obj.b)

##class bank:
##    b_name="sbi"
##    ifsc_code="sbi0053"
##    loc="mtp"
##    def __init__(self,name,age,pho):
##        self.name=name
##        self.age=age
##        self.pho=pho
##obj=bank("helo",33,"cbe")
##print(obj.pho)

##
##class laptop:
##    def__init__(self,ram,processor):
##        self.ram=ram
##        self.processor=processor
##        
    
##    def display(self):
##        print("laptop ram")
##def ret():
##    a=5
##    b=10
##    c=20
##    return a
##    return b
##    return c
##print(ret())

##def ret():
##    a=5
##    b=10
##    c=20
##    yield a
##    yield b
##    yield c    
##print(ret())
##ret_obj=ret()
##print(ret_obj.__next__())
##print(ret_obj.__next__())

##a={(1,2):"hello"}
##print(a[1,2])
##
##a={[1,2]:"hello"}
##print(a[1,2])



