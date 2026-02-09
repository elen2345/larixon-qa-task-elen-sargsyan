from asphalt_road import AsphaltRoad
from car import Car
from truck import Truck


if __name__ == "__main__":
    asphalt_road = AsphaltRoad()

    car = Car(7)
    truck = Truck(15, 2)

    asphalt_road.add_vehicle(car)
    asphalt_road.add_vehicle(truck)

    asphalt_road.fill_up(car, 80)
    asphalt_road.fill_up(truck, 250)

    distance = 500.0
    asphalt_road.drive(car, distance)
    asphalt_road.drive(truck, distance)

    asphalt_road.print_vehicle_remaining_fuels() 