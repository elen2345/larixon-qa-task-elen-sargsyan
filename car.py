from vehicle import Vehicle


class Car(Vehicle): # Car class inherits from Vehicle
    def __init__(self, fuel_consumption: float):
        self.fuel_level: float = 0.0 # Initialize fuel level to 0
        self.liters_per_hundred_km = fuel_consumption # Fuel consumption per km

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
    # Alternative implementation of drive method can include a check to prevent driving if fuel is insufficient, but the current implementation allows driving until fuel runs out
    
    def remaining_fuel(self) -> float:
        return self.fuel_level