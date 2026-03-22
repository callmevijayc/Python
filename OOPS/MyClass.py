class Student:
    def __init__(self, name, age): ## Constructor to initialize the attributes  
        self.name = name
        self.age = age      
    def display(self):       
        print("Name:", self.name)
        print("Age:", self.age)  
        
student1 = Student("Alice", 20)
student1.display()  
print(student1.name)
print(student1.age)
print(dir(student1))



class Banking:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")    

account1 = Banking("123456789", 1000)
account1.deposit(500)
account1.withdraw(200)
account1.withdraw(500)
print(account1.account_number)
print(account1.balance) 
 
