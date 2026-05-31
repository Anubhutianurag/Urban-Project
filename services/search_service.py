class SearchService:

    @staticmethod
    def search_by_hub(hubs, hub_name):

        if hub_name in hubs:
            return hubs[hub_name]

        return []

    @staticmethod
    def search_high_battery_vehicles(hubs):

        high_battery = []

        for vehicles in hubs.values():

            filtered = list(
                filter(
                    lambda vehicle:
                    vehicle.get_battery_percentage() > 80,
                    vehicles
                )
            )

            high_battery.extend(filtered)

        return high_battery