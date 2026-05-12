from abc import ABC, abstractmethod
class EcoRideMain:
    def __init__(self):
        print("Welcome to Eco-Ride Urban Mobility System!")

class Vehicle(ABC):
    def __init__(self, vehicle_id, model, battery_percentage):
        self.vehicle_id = vehicle_id
        self.model = model
        self.battery_percentage = battery_percentage

        #Initializing maintenance status and rental price as private attributes implying encapsulation
        self.__maintenance_status = "Good"
        self.__rental_price = 0.0
    
    #Get method for battery percentage
    @property
    def battery_percentage(self):
        return self._battery_percentage
    
    #Set method for battery percentage with battery validations
    @battery_percentage.setter
    def battery_percentage(self, value):
        #Validation check for battery percentage
        if value < 0 or value > 100:
            self._battery_percentage = 0
            print("You have entered battery percentage out of range. Battery percentage should be between 0 and 100, hence set to 0")
        else:
            self._battery_percentage = value
    
    #Get method for maintenance status
    def get_maintenance_status(self):
        return self.__maintenance_status

    #Set method for maintenance status
    def set_maintenance_status(self, status):
        if status not in ["Good", "Maintenance Needed", "Out of Service", "good", "maintenance needed", "out of service"]:
            raise ValueError("Error: Invalid maintenance status. Please choose from 'Good', 'Maintenance Needed', or 'Out of Service'.")
        self.__maintenance_status = status
    
    #Get method for rental price
    def get_rental_price(self):
        return self.__rental_price
    
    #Set method for rental price with validation
    def set_rental_price(self, price):
        if price < 0:
            self.__rental_price = 0.0
            print("Error: You have entered negative rental price. Rental price cannot be negative, hence set to 0.0")
        else:
            self.__rental_price = price
    
    @abstractmethod
    def calculate_trip_cost(self, distance):
        return self.__rental_price + 1 * distance

class ElectricCar(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, seating_capacity):
        super().__init__(vehicle_id, model, battery_percentage)
        self.seating_capacity = seating_capacity
    
    def calculate_trip_cost(self, distance):
        return 5 + 0.5 * distance

class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, max_speed_limit):
        super().__init__(vehicle_id, model, battery_percentage)
        self.max_speed_limit = max_speed_limit

    def calculate_trip_cost(self, time):
        return 1 + 0.15 * time
    
class GenericVehicle(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage):
        super().__init__(vehicle_id, model, battery_percentage)

    def calculate_trip_cost(self, distance):
        return super().calculate_trip_cost(distance)
# Main driver program
app = EcoRideMain()

#Testing for electric car with battery validation
vehicle1 = ElectricCar("V001", "EcoCar", 80, 4)
vehicle1.set_rental_price(10)
print(f"Vehicle ID: {vehicle1.vehicle_id}, Model: {vehicle1.model}, Battery: {vehicle1.battery_percentage}%, Maintenance Status: {vehicle1.get_maintenance_status()}, Rental Price: {vehicle1.get_rental_price()}")
trip_cost = vehicle1.calculate_trip_cost(10)
print(f"Trip cost for 10 km: {trip_cost}")

#Testing for electric scooter with battery validation
vehicle2 = ElectricScooter("S001", "EcoScooter", 60, 25)
vehicle2.set_rental_price(5)
print(f"Vehicle ID: {vehicle2.vehicle_id}, Model: {vehicle2.model}, Battery: {vehicle2.battery_percentage}%, Maintenance Status: {vehicle2.get_maintenance_status()}, Rental Price: {vehicle2.get_rental_price()}")
trip_cost = vehicle2.calculate_trip_cost(30)
print(f"Trip cost for 30 minutes: {trip_cost}")

#Testing for a generic vehicle
vehicle3 = GenericVehicle("G001", "PetrolCar", 10)
vehicle3.set_rental_price(30)
print(f"Vehicle ID: {vehicle3.vehicle_id}, Model: {vehicle3.model}, Battery: {vehicle3.battery_percentage}, Maintenance Status: {vehicle3.get_maintenance_status()}, Rental Price: {vehicle3.get_rental_price()}")
trip_cost = vehicle3.calculate_trip_cost(100)
print(f"Trip cost for 100 km: {trip_cost}")