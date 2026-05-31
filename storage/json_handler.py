import json


class JSONHandler:

    @staticmethod
    def save_fleet_data(hubs, filename="fleet_data.json"):

        fleet_data = {}

        for hub, vehicles in hubs.items():

            fleet_data[hub] = []

            for vehicle in vehicles:

                vehicle_data = {
                    "vehicle_id": vehicle.vehicle_id,
                    "model": vehicle.model,
                    "battery": vehicle.get_battery_percentage(),
                    "status": vehicle.get_maintenance_status(),
                    "rental_price": vehicle.get_rental_price()
                }

                fleet_data[hub].append(vehicle_data)

        with open(filename, "w") as file:
            json.dump(fleet_data, file, indent=4)

        print("Fleet data saved to JSON")

    @staticmethod
    def load_fleet_data(filename="fleet_data.json"):

        with open(filename, "r") as file:

            data = json.load(file)

        print(json.dumps(data, indent=4))