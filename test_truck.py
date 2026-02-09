from truck import Truck

# Positive cases for Truck class
def test_truck_initial_fuel_level():
    truck = Truck(10, 2)
    assert truck.remaining_fuel() == 0.0  # Initial fuel level should be 0

def test_truck_fill_up_increases_fuel_level():
    truck = Truck(10, 2)
    truck.fill_up(50)
    assert truck.remaining_fuel() == 50.0  # Fuel level should be 50 liters

def test_truck_drive_uses_fuel():
    truck = Truck(10, 2)
    truck.fill_up(50)
    truck.drive(100)
    assert truck.remaining_fuel() == 30.0  # Should consume 20 liters (for 2 trailers), remaining should be 30 liters

# Negative cases for Truck class
def test_truck_drive_more_than_fuel():
    truck = Truck(10, 2)
    truck.fill_up(50)
    truck.drive(300)  # Drive 300 km, which requires 60 liters
    assert truck.remaining_fuel() == 0.0  # Fuel level should not go negative, should be 0

def test_truck_fill_up_with_negative_liters():
    truck = Truck(10, 2)
    truck.fill_up(-10)  # Attempt to fill up with negative liters
    assert truck.remaining_fuel() == 0.0  # Fuel level cannot be negative, should remain 0

def test_truck_drive_zero_distance():
    truck = Truck(10, 2)
    truck.fill_up(20)
    truck.drive(0)  # Drive 0 km
    assert truck.remaining_fuel() == 20.0  # Fuel level should remain unchanged

def test_truck_fill_up_zero_liters():
    truck = Truck(10, 2)
    truck.fill_up(0)
    assert truck.remaining_fuel() == 0.0  # Fuel level should remain unchanged
