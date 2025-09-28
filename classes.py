from abc import ABC, abstractmethod
class Car:
    def __init__(self,make,model,price):
        self.model = model
        self.make = make
        self.price = price
    def show_info(self):
        print(f'{self.__class__.__name__} with these attributes: {self.make}, {self.model}, {self.price}',end = ' ')
    
class ElectricCar(Car):
    def __init__(self,make,model,price,battery_capacity,charging_time):
        super().__init__(model,make,price)
        self.battery_capacity = battery_capacity
        self.charging_time = charging_time
    def show_info(self):
        super().show_info()
        print(f'{self.battery_capacity}, {self.charging_time}')

class HybridCar(Car):
    def __init__(self,model,make,price,fuel_efficiency,electric_range):
        super().__init__(model,make,price)
        self.fuel_efficiency = fuel_efficiency
        self.electric_range = electric_range
    def show_info(self):
        super().show_info()
        print(f'{self.electric_range}, {self.fuel_efficiency}')

class Inventory:
    def __init__(self):
        self.cars = []
    def add_car(self,car):
        self.cars.append(car)
        print('car added')
    def delete_car(self,car):
        try:
            self.cars.remove(car)
        except ValueError:
            print('no such car')
        else:
            print('car deleted succesfully')
    def displaying_cars(self):
        for i in self.cars:
            i.show_info()
            print()
class Customer:
    def __init__(self,name,contact_info):
        self.name = name
        self.contact_info = contact_info
        self.purchased_cars = []
    def search(self,inv):
        sym = input('which criteria you want to search\n1. make\n2. model\n3. max price\n')
        if sym == '1':
            mk = input('enter make')
            for i in inv.cars:
                if i.make == mk:
                    i.show_info()
        elif sym == '2':
            md = input('enter model')
            for i in inv.cars:
                if i.model == md:
                    i.show_info()
        elif sym == '3':
            mp = int(input('enter max price'))
            for i in inv.cars:
                if i.price <= mp:
                    i.show_info()
        else:
            print('wrong input')
            return 
        
class SalesOperations(ABC):
    @abstractmethod
    def initiate_sale(self):
        ...
    @abstractmethod
    def generate_receipt(self):
        ...
    @abstractmethod
    def display_sales_history(self):
        ...

