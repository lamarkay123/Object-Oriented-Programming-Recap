from abc import ABC , abstractmethod
#abstraction
class Person(ABC):
    def __init__(self,name,age):
        self.name = name
        self.__age = age
    #Encapsulation using getter
    def get_age(self):
        return self.__age 
    #Encaps using setter
    def set_age(self,age):
        if age > 0:  
            self.__age = age
        else:
            print("Age musst be greater than 0")
    @abstractmethod
    def display_role(self):
        pass
    #inheritance
class Student(Person):
    def __init__(self,name ,age, grade):
        super().__init__(name,age)
        self.grade = grade
    #polymorphism
    def display_role(self):
        print(f"{self.name} is a Student in grade {self.grade}")
class Teacher(Person):
    def __init__(self, name , age , subject):
        super().__init__(name,age)
        self.subject = subject
    #polymorphism
    def display_role(self):
        print(f"{self.name} is  a teacher of {self.subject}")
#object-run the class methods
student1 = Student("Alice", 16 ,10)
teacher1= Teacher("Mr John", 35, "Mathematics")
#using polymorph
people = [student1,teacher1]
for person in people:
    person.display_role()
    print("Age:",person.get_age())
    print()