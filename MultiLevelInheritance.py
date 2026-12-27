class A:
    def hello(self):
        return 'A'
class B(A):
    def hello(self):
        return 'B'
class C(A):
    def hello(self):
        return 'c'
#class D(B,C): 
# #MRO (<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)
#    pass

class D(C,B):
    pass
d=D()
print(d.hello())
print(D.__mro__)
