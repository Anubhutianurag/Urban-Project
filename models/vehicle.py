from abc import ABC, abstractmethod


class Vehicle(ABC):

    def __init__(self, vehicle_id, model, battery_percentage,
                 maintenance_status, rental_price):

        self.vehicle_id = vehicle_id
        self.model = model

        self.__battery_percentage = battery_percentage
        self.__maintenance_status = maintenance_status
        self.__rental_price = rental_price

    # Battery Percentage Getter
    def get_battery_percentage(self):
        return self.__battery_percentage

    # Battery Percentage Setter
    def set_battery_percentage(self, battery_percentage):
        if 0 <= battery_percentage <= 100:
            self.__battery_percentage = battery_percentage
        else:
            print("Battery percentage must be between 0 and 100")

    # Maintenance Status Getter
    def get_maintenance_status(self):
        return self.__maintenance_status

    # Maintenance Status Setter
    def set_maintenance_status(self, status):
        self.__maintenance_status = status

    # Rental Price Getter
    def get_rental_price(self):
        return self.__rental_price

    # Rental Price Setter
    def set_rental_price(self, price):
        self.__rental_price = price

    # Equality Check for UC7
    def __eq__(self, other):
        if isinstance(other, Vehicle):
            return self.vehicle_id == other.vehicle_id
        return False
    def __str__(self):
        return (
            f"Vehicle ID: {self.vehicle_id}, "
            f"Model: {self.model}, "
            f"Battery: {self.get_battery_percentage()}%"
        )

    # Abstract Method
    @abstractmethod
    def calculate_trip_cost(self, distance):
        pass