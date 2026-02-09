from vehicle import Vehicle


class Truck(Vehicle): # Car class inherits from Vehicle
    def __init__(self, fuel_consumption: float, number_of_trailers: int):
        self.fuel_level: float = 0.0 # Initialize fuel level to 0
        self.liters_per_hundred_km = fuel_consumption * number_of_trailers # Fuel consumption per 100 km depends on number of trailers

    def fill_up(self, liters: int):
        if liters < 0:
            print("Error: Cannot fill up with a negative amount.")
            return
        self.fuel_level += liters
    # Alternatively, we could raise an exception for invalid/negative input, but for now we will keep it simple

    def drive(self, distance: float):
        fuel_consumed = distance * self.liters_per_hundred_km / 100 # Calculate fuel consumed based on distance and fuel consumption rate
        if self.fuel_level >= fuel_consumed:
            self.fuel_level -= fuel_consumed # Subtract the consumed fuel from the fuel level
        else:
            self.fuel_level = 0 # fuel level cannot be negative

    def remaining_fuel(self) -> float:
        return self.fuel_level