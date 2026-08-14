# the decorator function which takes function then it creartes neew function inside its body that is wrapper 


def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper
 
@my_decorator
def say_hello():
    print("Hello!")
 
say_hello()

'''f= decorator (say_hello) # This is equivalent to say_hello()
pritn(f())'''