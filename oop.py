# OOP
class Class1:
    x = 5
c1 = Class1()
# print(Class1.x)
# print(c1.x)

class Person:
    # pass
    # Pembahasan 1 __init__
    def __init__(self, name, age):
        self.name = name
        self.age = age
    # Pembahasan 2 __str__
    # dengan __str__ agar bisa di print dengan kembalian dari __str__, jika tidak maka kembaliannya akan __main__.Object ranom
    def __str__(self):
        return f"My name is {self.name}, i am {self.age}"
    def fn1(self):
        return "Hello my name is " + self.name
    def fn2(self, country):
        return f"Hello my name is {self.name} and i am from {country}"
    
ahmad = Person("Ahmad", 36)
abdul = Person("Abdul", 40)

abdul_name = abdul.name
ahmad_name = ahmad.name
ahmad_age = ahmad.age
ahmad_str = ahmad
ahmad_fn1 = ahmad.fn1()
ahmad_fn2 = ahmad.fn2("Indonesia")
# print(ahmad_fn2)

# MODIFY
abdul.name = "Abdul Rahman"
del abdul.age
del abdul
# print(abdul.name)

# INHERITANCE
class Student(Person):
    def __init__(self, name, age, year):
        super().__init__(name, age)
        self.year = year
    def child_fn1(self):
        return "Child, Hello my name is " + self.name

siti = Student("Siti", 20, 3)
siti_str = siti
siti_child_fn1 = siti.child_fn1()
# print(siti_child_fn1)


# ITERATOR
# menggunakan __iter__, __next__, bisa diterapkan kepada semua yang iterable
# Iterasi bisa dilakukan dengan for loop
my_str = "Hai"
my_str_it = iter(my_str)
# print(next(my_str_it))
# print(next(my_str_it))
# print(next(my_str_it))
# Membuat iterator sendiri
class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self

  def __next__(self):
    # x = self.a
    # self.a += 1
    # return x
    if self.a <= 20:
      x = self.a
      self.a += 1
      return x
    else:
      raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)

# print(next(myiter))
# print(next(myiter))
# print(next(myiter))


# POLYMORPHISM
# artinya "Banyak Bentuk", methods/functions/operators with the same name that can be executed on many objects or classes.
# misalnya len() bisa digunakan untuk string, list, tuple, set, dictionary, dan lain-lain
# Class Polymorphism
class Poly1:
   def panggil(self):
      print("Polymorphism 1")
class Poly2:
   def panggil(self):
      print("Polymorphism 2")
class Poly3:
   def panggil(self):
      print("Polymorphism 3")

obj1 = Poly1()
obj2 = Poly2()
obj3 = Poly3()

for x in (obj1, obj2, obj3):
    pass
    # x.panggil()