import classes
class SalesPerson(classes.SalesOperations):
    def __init__(self,name,commision_rate):
        self.name = name
        self.commision_rate = commision_rate
        self.sales_history = {}
        self.income = 0
    def initiate_sale(self,customer,car):
        self.sales_history[customer] = car
        self.income += car.price * self.commision_rate / 100
        self.generate_receipt(customer,car)
    def generate_receipt(self,customer,car):
        print(f'{customer.name} bought {car.__class__.__name__} for {car.price}$')
    def display_sales_history(self):
        for i in self.sales_history.keys():
            print(f'{i.name} bought {self.sales_history[i].__class__.__name__}')

h = classes.HybridCar('tesla','model x',1500,150,54)
c = classes.Car('toyota','camry',1200)
i = classes.Inventory()
i.add_car(h)
cs = classes.Customer('Arayik',+374564545)
i.add_car(c)
s = SalesPerson('Artyom',4)
s.initiate_sale(cs,c)