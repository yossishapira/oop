from abc import ABC, abstractmethod
from math import pi

class Book:
    def __init__(self,title:str,author:str,content:str): 
        self.title = title
        self.author = author
        self.content = content
    def __str__(self):
        return f"title: {self.title} author: {self.author} content: {self.content}"
    
class Save_to_list:
    def __init__(self):
        self.book_list = []
    def save_to_list(self,book:Book):
        self.book_list.append(book)
    def print_list(self):
        for book in  self.book_list:
            print(book)

# book1 = Book("aa","bb","cc")         
# book2 = Book("dd","ee","vv")
# save_to_list1 = Save_to_list()
# save_to_list2 = Save_to_list()
# save_to_list1.save_to_list(book1)
# save_to_list2.save_to_list(book2)
# save_to_list1.print_list()
# save_to_list2.print_list()

class Student:
    def __init__(self,name:str,grades:list):
        self.name = name
        self.grades = grades

class GradeCalculator:
    def __init__(self):
        pass

    @staticmethod
    def gradeCalculator(grades:list):
        return sum(grades) / len(grades)
    
# student = Student("yossi",[48,45,80,75,90,90,90,90,90,90,90,90,100])
# print(student.name,GradeCalculator.gradeCalculator(student.grades))

class Order:
    def __init__(self,items:list,total_price:float):
        self.items = items
        self.total_price = total_price

class InvoicePrinter:
    def __init__(self):
        pass
    def print_invoice(self,order:Order):
        print(f"items: {order.items} total_price: {order.total_price}")

# order = Order(["xx","vv"],578)
# invoicePrinter = InvoicePrinter()
# invoicePrinter.print_invoice(order)


class Shape(ABC):
    @abstractmethod
    def area():
        pass
    
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self):
       return self.radius ** 2 * pi

class Square(Shape):
    def __init__(self,side):
        self.side = side
    def area(self):
       return self.side * self.side
    

class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
       return self.length * self.width
    

# circle = Circle(5)
# square = Square(3)
# rectangle = Rectangle(4,6)
# print(f"Area of ​​the circle: {circle.area()}")
# print(f"Area of ​​the square: {square.area()}")
# print(f"Area of ​​the rectangle: {rectangle.area()}")

class Paymeny:
    def __init__(self,amount):
        self.amount = amount
    def pay(self):
        print(self.amount)

class CreditCardPayment(Paymeny):
    def __init__(self,amount):
        super().__init__(amount)

class PayPalPayment(Paymeny):
    def __init__(self,amount):
        super().__init__(amount)

class CryptoPayment(Paymeny):
    def __init__(self,amount):
        super().__init__(amount)



# cryptopayment = CryptoPayment(100)
# paypalpayment = PayPalPayment(50)
# cryptopayment = CryptoPayment(15)
# cryptopayment.pay()
# paypalpayment.pay()
# cryptopayment.pay()


class Notifier:
    def __init__(self,message):
        self.message = message
    def send(self):
        print(self.message)

class EmailNotifier(Notifier):
    def __init__(self,message):
        super().__init__(message)

class SMSNotifier(Notifier):
    def __init__(self,message):
        super().__init__(message)

class PushNotifier(Notifier):
     def __init__(self,message):
        super().__init__(message)


# emailnotifier = EmailNotifier("ai")
# smsnotifier = SMSNotifier("haloo")
# pushnotifier = PushNotifier("bi")
# emailnotifier.send()
# smsnotifier.send()
# pushnotifier.send()

class Birdunit:
    def __init__(self):
        pass

class Drone(Birdunit):
    def __init__(self):
        pass
    def fly(self):
        return "can fly"
    
class Tank(Birdunit):
    def __init__(self):
        pass
    def fly(self):
        return "should not fly"

# drone = Drone()
# tank = Tank()
# print(drone.fly())
# print(tank.fly())

# The idea that this is not good is because the subclass
#  is supposed to add to it and differentiate between the
#  functions, and if the bird can't fly I won't call it in the fly function.

class FlyingUnit:
    def __init__(self):
        pass

    def fly(self):
        return "can fly"

class GroundUnit:
    def __init__(self):
        pass

    def Not_to_fly(self):
        return "should not fly"

class Drone(FlyingUnit ):
    def __init__(self):
        pass

class Tank(GroundUnit):
    def __init__(self):
        pass


# drone = Drone()
# tank = Tank()
# print(drone.fly())
# print(tank.Not_to_fly())