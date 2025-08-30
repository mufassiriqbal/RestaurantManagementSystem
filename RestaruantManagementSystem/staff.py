from person import Person
class Staff(Person):
    def __init__(self, name, address,staff_id):
        super().__init__(name, address)
        self.staff_id = staff_id
    
    def __str__(self):
        return super().__str__()  + f"Staff ID {self.staff_id}"
    
class SalariedStaff(Staff):
    def __init__(self, name, address, staff_id,salary):
        super().__init__(name, address, staff_id)
        self.salary = salary

    def __str__(self):
        return super().__str__() + f"Slaray : {self.salary} "
    
class NonSalaried(Staff):
    def __init__(self, name, address, staff_id):
        super().__init__(name, address, staff_id)
    
    def __str__(self):
        return super().__str__()