# Decorator = A function that extends the behaviour of another function #             without modifying the base function
#             Pass the base function as an argument to the decorator

#             @add_sprinkles
#             get_ice_cream("vanilla")

# Wrapper functions are important because we want the decortor function to run only when the base fucntion is called; without inner function(wrapper) the decorator will automatically run without even calling the base function 

# def decorator(f):
#     def wrapper():
#         print("Before")
#         f()
#         print("After")
#     return wrapper

# @decorator
# def func():
#     print("Hello")

# func()

def add_sprinkles(func):
    def wrapper(*args,**kwargs):
        print("*Sprinkles added 🎊*")
        func(*args,**kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args,**kwargs):
        print("*Fudge added 🍫*")
        func(*args,**kwargs)
    return wrapper

@add_fudge
@add_sprinkles
def get_ice_cream(flavour):
    print(f"Here is your {flavour} ice cream 🍦")

get_ice_cream("Vanilla")