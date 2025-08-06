
def f(n):
    if n <= 1 :
        return 1

    a = f(n-1) 
    print(a,n)
    return n * (f(n-1)) 
    
# print(f(5)) 

# def feb(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
    
#     print(feb(n-1))
#     return feb(n-1) + feb(n-2)

# print(feb(6))   

def f(n):
    if n <= 1:
        return 0
    f(n-1)
    print(n,'first')
    f(n-1)
    print(n,'second')


f(3)    