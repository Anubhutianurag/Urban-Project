from models.electric_car import ElectricCar
from models.electric_scooter import ElectricScooter
from services.fleet_manager import FleetManager
from services.search_service import SearchService
from services.analytics_service import AnalyticsService
from services.sorting_service import SortingService
from storage.csv_handler import CSVHandler
from storage.json_handler import JSONHandler

print("Welcome to Eco-Ride Urban Mobility System")

# ---------------- UC1 Testing ----------------
print("\n--- UC1 Testing ---")

v1 = ElectricCar(
    "V101",
    "Tesla",
    85,
    "Available",
    50,
    5
)

print("Vehicle ID:", v1.vehicle_id)
print("Model:", v1.model)
print("Battery:", v1.get_battery_percentage())

# ---------------- UC2 Testing ----------------
print("\n--- UC2 Testing ---")

print("Current Battery:", v1.get_battery_percentage())

v1.set_battery_percentage(95)
print("Updated Battery:", v1.get_battery_percentage())

v1.set_battery_percentage(150)

print("Maintenance Status:", v1.get_maintenance_status())

v1.set_maintenance_status("Under Maintenance")
print("Updated Status:", v1.get_maintenance_status())

print("Rental Price:", v1.get_rental_price())

v1.set_rental_price(75)
print("Updated Price:", v1.get_rental_price())

# ---------------- UC3 Testing ----------------
print("\n--- UC3 Testing ---")

car1 = ElectricCar(
    "C101",
    "Tesla Model Y",
    90,
    "Available",
    100,
    5
)

scooter1 = ElectricScooter(
    "S101",
    "Ather 450X",
    80,
    "On Trip",
    20,
    90
)

print("Car Model:", car1.model)
print("Car Seats:", car1.seating_capacity)

print("Scooter Model:", scooter1.model)
print("Scooter Max Speed:", scooter1.max_speed_limit)

# ---------------- UC4 Testing ----------------
print("\n--- UC4 Testing ---")

print("Car Trip Cost:", car1.calculate_trip_cost(10))
print("Scooter Trip Cost:", scooter1.calculate_trip_cost(10))

# ---------------- UC5 Testing ----------------
print("\n--- UC5 Testing ---")

print("Car Fare:", car1.calculate_trip_cost(20))
print("Scooter Fare:", scooter1.calculate_trip_cost(20))

# ---------------- Polymorphism Demo ----------------
print("\n--- Polymorphism Demo ---")

vehicles = [car1, scooter1]

for vehicle in vehicles:
    print(vehicle.calculate_trip_cost(20))

# ---------------- UC6 Testing ----------------
print("\n--- UC6 Testing ---")

fleet = FleetManager()

# Console Input for Hub Creation
hub_name = input("Enter a New Hub Name: ")
fleet.add_hub(hub_name)

# Predefined Hubs
fleet.add_hub("Downtown")
fleet.add_hub("Airport")

# Add Vehicles to Hubs
fleet.add_vehicle_to_hub("Downtown", car1)
fleet.add_vehicle_to_hub("Airport", scooter1)

print("\nFleet Hubs:")

for hub, vehicles in fleet.hubs.items():
    print(f"\nHub: {hub}")

    for vehicle in vehicles:
        print(vehicle.model)
# ---------------- UC7 Testing ----------------
print("\n--- UC7 Testing ---")

# Duplicate Vehicle ID Test
duplicate_car = ElectricCar(
    "C101",  # Same ID as car1
    "Tesla Model X",
    85,
    "Available",
    120,
    7
)

fleet.add_vehicle_to_hub("Downtown", duplicate_car)

# Optional Test - Unique Vehicle ID
new_car = ElectricCar(
    "C102",
    "Tesla Model X",
    85,
    "Under Maintenance",
    120,
    7
)

fleet.add_vehicle_to_hub("Downtown", new_car)

print("\nUpdated Downtown Hub Vehicles:")

for vehicle in fleet.hubs["Downtown"]:
    print(vehicle.vehicle_id, "-", vehicle.model)
# ---------------- UC8 Testing ----------------
print("\n--- UC8 Testing ---")

# Search by Hub
print("\nVehicles in Downtown Hub:")

vehicles_in_hub = SearchService.search_by_hub(
    fleet.hubs,
    "Downtown"
)

for vehicle in vehicles_in_hub:
    print(vehicle.model)

# Search by Battery > 80%
print("\nVehicles with Battery > 80%:")

high_battery_vehicles = SearchService.search_high_battery_vehicles(
    fleet.hubs
)
for vehicle in high_battery_vehicles:
    print(
        vehicle.model,
        "-",
        vehicle.get_battery_percentage(),
        "%"
    )
# ---------------- UC9 Testing ----------------
print("\n--- UC9 Testing ---")

categorized = fleet.categorize_vehicles()

print("\nCars:")

for car in categorized["Car"]:
    print(
        "Model:", car.model,
        "| Battery:", car.get_battery_percentage(),
        "| Seats:", car.seating_capacity
    )

print("\nScooters:")

for scooter in categorized["Scooter"]:
    print(
        "Model:", scooter.model,
        "| Battery:", scooter.get_battery_percentage(),
        "| Max Speed:", scooter.max_speed_limit
    )
# ---------------- UC10 Testing ----------------
print("\n--- UC10 Testing ---")

analytics = AnalyticsService.fleet_analytics(
    fleet.hubs
)

print("\nFleet Status Summary")

for status, count in analytics.items():
    print(status, ":", count)
# ---------------- UC11 Testing ----------------
print("\n--- UC11 Testing ---")

sorted_vehicles = SortingService.sort_vehicles_by_model(
    fleet.hubs["Downtown"]
)
print("\nVehicles Sorted by Model:")

for vehicle in sorted_vehicles:
    print(vehicle)
# ---------------- UC12 Testing ----------------
print("\n--- UC12 Testing ---")

all_vehicles = []

for vehicle_list in fleet.hubs.values():
    all_vehicles.extend(vehicle_list)

# Sort by Battery
print("\nVehicles Sorted by Battery:")

battery_sorted = SortingService.sort_by_battery(
    all_vehicles
)

for vehicle in battery_sorted:
    print(
        vehicle.model,
        "-",
        vehicle.get_battery_percentage(),
        "%"
    )

# Sort by Rental Price
print("\nVehicles Sorted by Rental Price:")

price_sorted = SortingService.sort_by_price(
    all_vehicles
)

for vehicle in price_sorted:
    print(
        vehicle.model,
        "- ₹",
        vehicle.get_rental_price()
    )
# ---------------- UC13 Testing ----------------
print("\n--- UC13 Testing ---")

CSVHandler.save_fleet_data(fleet.hubs)

print("\nLoading Fleet Data:")

CSVHandler.load_fleet_data()
# ---------------- UC14 Testing ----------------
print("\n--- UC14 Testing ---")

JSONHandler.save_fleet_data(fleet.hubs)

print("\nLoading Fleet Data from JSON:")

JSONHandler.load_fleet_data()
