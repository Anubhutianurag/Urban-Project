class AnalyticsService:

    @staticmethod
    def fleet_analytics(hubs):

        status_count = {
            "Available": 0,
            "On Trip": 0,
            "Under Maintenance": 0
        }

        for vehicles in hubs.values():

            for vehicle in vehicles:

                status = vehicle.get_maintenance_status()

                if status in status_count:
                    status_count[status] += 1

        return status_count