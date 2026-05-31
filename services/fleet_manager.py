from models.electric_car import ElectricCar
from models.electric_scooter import ElectricScooter


class FleetManager:

    def __init__(self):
        self.hubs = {}

    # UC6 - Add Hub
    def add_hub(self, hub_name):
        if hub_name not in self.hubs:
            self.hubs[hub_name] = []
            print(f"{hub_name} Hub Added")
        else:
            print("Hub already exists")

    # UC7 - Add Vehicle with Duplicate Check
    def add_vehicle_to_hub(self, hub_name, vehicle):

        if hub_name in self.hubs:

            existing_ids = [
                v.vehicle_id
                for v in self.hubs[hub_name]
            ]

            if vehicle.vehicle_id in existing_ids:
                print("Duplicate Vehicle ID not allowed")
            else:
                self.hubs[hub_name].append(vehicle)
                print(f"{vehicle.model} added to {hub_name}")

        else:
            print("Hub not found")

    # UC9 - Categorized View
    def categorize_vehicles(self):

        categorized = {
            "Car": [],
            "Scooter": []
        }

        for vehicles in self.hubs.values():

            for vehicle in vehicles:

                if isinstance(vehicle, ElectricCar):
                    categorized["Car"].append(vehicle)

                elif isinstance(vehicle, ElectricScooter):
                    categorized["Scooter"].append(vehicle)

        return categorized