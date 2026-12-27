class Dog:                #This is Duck Typing
    def speak(self):
        return 'Bow Bow'

class Cat:
    def speak(self):
        return 'Meow'

class Robot:
    def speak(self):
        return 'Hello'

def make_noice(obj):
    return obj.speak()

d=Dog()
c=Cat()
r=Robot()

print(make_noice(d))
print(make_noice(c))
print(make_noice(r))
    