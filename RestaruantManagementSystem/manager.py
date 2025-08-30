from staff import SalariedStaff
class Manager(SalariedStaff):
    def __init__(self, name, address, staff_id, salary,allounce):
        super().__init__(name, address, staff_id, salary)
        self.allounce = allounce
    
    def financialState(self):
        return self.salary + self.allounce
    
    def __str__(self):
        return super().__str__() + f"Total Earning : {self.financialState()}"

# manager1 = Manager("Ali","kohat university ", 3245 , 20000,3000)
# print(manager1)