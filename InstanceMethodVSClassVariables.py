class Employee:
    count=0
    def __init__(self,name,salary):
        self.salary=salary
        self.name=name
        Employee.count+=1
    def give_raise(self,percentage):
        #incriment=self.salary*percentage/100
        self.salary+=self.salary*percentage/100
        return self.salary

    @classmethod
    def get_count(cls):
        return cls.count

    @classmethod
    def from_string(cls,text):
        name,salary=text.split('-')
        return cls(name,int(salary))
    @staticmethod
    def is_valid_salary(amount):
        if amount>0:
            return True
        return False

print(Employee.is_valid_salary(2000))
print(Employee.is_valid_salary(-2000))
    
e1=Employee('Ravi',50000)
e2=Employee('Raju',5000)

e3=Employee.from_string('Phani-50000')
print(e3.name,e3.salary)
print(e3.__dict__)





print(e2.salary)
print(e2.give_raise(100))
print(Employee.count)

print()