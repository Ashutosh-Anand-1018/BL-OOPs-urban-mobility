class EcoRideMain:
    def __init__(self):
        print("Welcome to Eco-Ride Urban Mobility System!")

class Vehicle:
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

class ElectricCar(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, seating_capacity):
        super().__init__(vehicle_id, model, battery_percentage)
        self.seating_capacity = seating_capacity

class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, max_speed_limit):
        super().__init__(vehicle_id, model, battery_percentage)
        self.max_speed_limit = max_speed_limit

# Main driver program
app = EcoRideMain()
vehicle1 = Vehicle("V001", "EcoBike", 25)
print(f"Vehicle ID: {vehicle1.vehicle_id}, Model: {vehicle1.model}, Battery: {vehicle1.battery_percentage}%")

#Maintenance status and rental price updates
# vehicle1.set_maintenance_status("Out of Service")
print(f"Vehicle Maintenance Status: {vehicle1.get_maintenance_status()}")
vehicle1.set_rental_price(25.0)
print(f"Vehicle Rental Price: {vehicle1.get_rental_price():.2f}")

electric_car = ElectricCar("V002", "RangeCar", 85, 5)
print(f"Electric car id: {electric_car.vehicle_id}, Model: {electric_car.model}, Battery: {electric_car.battery_percentage}, Seating capacity: {electric_car.seating_capacity}")

electric_scooter = ElectricScooter("V003", "SpeedScooter", 90, 50)
print(f"Electric scooter id: {electric_scooter.vehicle_id}, Model: {electric_scooter.model}, Battery: {electric_scooter.battery_percentage}, Max speed limit: {electric_scooter.max_speed_limit} km/h")