class Engine:
    def __init__(self,hp):
        self.hp=hp
    def start(self):
        return 'Engine Started'

class Car:
    def __init__(self,brand,hp):
        self.engine=Engine(hp)

c1=Car('Toyota',250)

print(c1.engine.start())
print(c1.engine.hp)

print(c1.__dict__)

        