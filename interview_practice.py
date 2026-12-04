def test(*args, **kwargs):
  print(type(args), type(kwargs))
test() # <class 'tuple'> <class 'dict'>
test(1) # <class 'tuple'> <class 'dict'>
test(1,x=2) # <class 'tuple'> <class 'dict'>
test(x=2) # <class 'tuple'> <class 'dict'>
# test(1,x=2,3) # error

class A:
  def __init__(a,b):print(a,b)
 
# A() # TypeError: A.__init__() missing 1 required positional argument: 'b'
A(1) # Not error
# A(1,2) # TypeError: A.__init__() takes 2 positional arguments but 3 were given