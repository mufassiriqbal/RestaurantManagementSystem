from staff import NonSalaried
class Waiter(NonSalaried):
    def __init__(self, name, address, staff_id,tip,comision):
        super().__init__(name, address, staff_id)
        self.tip = tip
        self.comision = comision

    def financialState(self):
        return self.tip+ self.comision
    
    def __str__(self):
        return super().__str__() + f"\nEarninig : {self.financialState()}"
    
# waiter1 = Waiter("mufassir","jhammat attock",343,100,200)
# print(waiter1)
    
