# we have to write a code for fibonacci series but we dont want to write it now so we will use pass statement
'''
fib(0)=0
fib(1)=1
fib(2)=fib(0)+fib(1)=0+1=1'''

def fib(n):
        if n<=0:
            return 0
    elif n==1:
        return 1
    else:
        return fib(n-1)+fib(n-2)
    
    
   