from manager import Manager
from chef import Chef
from waiter import Waiter
class StaffSidePannel:
    def __init__(self):
        self.__manager = []
        self.__chef = []
        self.__waiter = []

    def add_manager(self):
        if self.__manager != 0:
            name = input("Enter the name of manager")
            address = input("Enter the address")
            staffId = int(input("Enter the staff id"))
            salary = flaot(input("Enter the salary"))
            alloance = flaot(input("Enter the alloance"))
            manager = Manager(name,address,staffId,salary,alloance)
        self.__manager.append(manager)
        print("Manager Added sucessfully!")
    
    def add_chef(self):
        while True:
            name = input("Enter the name of manager")
            address = input("Enter the address")
            staffId = int(input("Enter the staff id"))
            salary = flaot(input("Enter the salary"))
            speciality = input("Enter the speciality of chef")
            chef = Chef(name,,address,staffId,salary,salary)

            sentinel = input("Do you want to add another product? (y/n): ")
            if sentinel != "y" and sentinel != "n":
                print("Invalid input. Please enter 'y' or 'n'.")
                continue
            elif sentinel == "n":
                break

        self.__chef.append(chef)
        print("Chef Added sucessfully!")
    
    


