class EcoRideMain:
    def __init__(self):
        print("Welcome to Eco-Ride Urban Mobility System!")

class Vehicle:
    def __init__(self, vehicle_id, model, battery_percentage):
        self.vehicle_id = vehicle_id
        self.model = model
        self.battery_percentage = battery_percentage

app = EcoRideMain()
vehicle_id = input("Enter Vehicle ID: ")
model = input("Enter Vehicle Model: ")
battery_percentage = int(input("Enter Battery Percentage: "))
v1 = Vehicle(vehicle_id, model, battery_percentage)
print(f"Vehicle ID: {v1.vehicle_id}, Model: {v1.model}, Battery: {v1.battery_percentage}%")