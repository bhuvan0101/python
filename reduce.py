from functools import reduce 
def red(a,b):
    return a+b
a=[1,2,3,4,5]
call=reduce(red,a)
print(call)
