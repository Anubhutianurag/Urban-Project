import csv


class CSVHandler:

    @staticmethod
    def save_fleet_data(hubs, filename="fleet_data.csv"):

        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Hub",
                "Vehicle ID",
                "Model",
                "Battery",
                "Status",
                "Rental Price"
            ])

            for hub, vehicles in hubs.items():

                for vehicle in vehicles:

                    writer.writerow([
                        hub,
                        vehicle.vehicle_id,
                        vehicle.model,
                        vehicle.get_battery_percentage(),
                        vehicle.get_maintenance_status(),
                        vehicle.get_rental_price()
                    ])

        print("Fleet data saved to CSV")

    @staticmethod
    def load_fleet_data(filename="fleet_data.csv"):

        with open(filename, "r") as file:

            reader = csv.reader(file)

            for row in reader:
                print(row)