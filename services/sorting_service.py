class SortingService:

    # UC11 - Sort by Model Name
    @staticmethod
    def sort_vehicles_by_model(vehicles):

        return sorted(
            vehicles,
            key=lambda vehicle: vehicle.model
        )

    # UC12 - Sort by Battery (Highest First)
    @staticmethod
    def sort_by_battery(vehicles):

        return sorted(
            vehicles,
            key=lambda vehicle:
            vehicle.get_battery_percentage(),
            reverse=True
        )

    # UC12 - Sort by Rental Price (Highest First)
    @staticmethod
    def sort_by_price(vehicles):

        return sorted(
            vehicles,
            key=lambda vehicle:
            vehicle.get_rental_price(),
            reverse=True
        )