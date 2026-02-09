from car import Car

# Positive cases for Car class
def test_car_initial_fuel_level():
    car = Car(10)
    assert car.remaining_fuel() == 0.0  # Initial fuel level should be 0

def test_car_fill_up_increases_fuel_level():
    car = Car(10)
    car.fill_up(50)
    assert car.remaining_fuel() == 50.0  # Fuel level should be 50 liters

def test_car_drive_uses_fuel():
    car = Car(10)
    car.fill_up(50)
    car.drive(100)
    assert car.remaining_fuel() == 40.0  # Should consume 10 liters, remaining should be 40 liters

# Negative cases for Car class
def test_car_drive_more_than_fuel():
    car = Car(10)
    car.fill_up(20)
    car.drive(300)  # Drive 300 km, which requires 30 liters
    assert car.remaining_fuel() == 0.0  # Fuel level should not go negative, should be 0

def test_car_fill_up_with_negative_liters():
    car = Car(10)
    car.fill_up(-10)
    assert car.remaining_fuel() == 0.0  # Fuel level cannot be negative, should remain 0

def test_car_drive_zero_distance():
    car = Car(10)
    car.fill_up(20)
    car.drive(0)
    assert car.remaining_fuel() == 20.0  # Fuel level should remain unchanged

def test_car_fill_up_zero_liters():
    car = Car(10)
    car.fill_up(0)
    assert car.remaining_fuel() == 0.0  # Fuel level should remain unchanged
