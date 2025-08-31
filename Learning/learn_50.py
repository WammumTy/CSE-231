class Car:
    def __init__(self, make, model, year, mileage):
        self.make = make
        self.model = model
        self.year = year
        self.mileage = mileage

    def __str__(self):
        return f"{self.year} {self.make} {self.model} with {self.mileage} miles"
    
    def drive(self, miles):
        self.mileage += miles
    def is_older_than(self, year):
        return self.year < year
    def __lt__(self, other):
        return self.mileage < other.mileage
    def needs_maintenance(self):
        return self.mileage > 100000
