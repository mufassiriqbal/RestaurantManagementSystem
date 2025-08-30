from staff import SalariedStaff
class Chef(SalariedStaff):
    def __init__(self, name, address, staff_id, salary,speciality):
        super().__init__(name, address, staff_id, salary)
        self.speciality = speciality
    
    def financialState(self):
        return self.salary
    
    def __str__(self):
        return super().__str__() + f"\nSpeciality: {self.speciality}"


# chef1 = Chef("Chef" , "kohat university", 3434, 230000 , "pizza baker")
# print(chef1)