def calculate_fare(distance, passengers, vehicle, booking_time, discount):
    if distance <= 0:
        raise ValueError("Invalid distance")

    if passengers <= 0 or passengers > 6:
        raise ValueError("Invalid passenger count")

    if vehicle not in ["Bike", "Sedan", "SUV", "Premium"]:
        raise ValueError("Invalid vehicle")

    if booking_time < 0 or booking_time > 23:
        raise ValueError("Invalid booking time")

    base = {
        "Bike": 30,
        "Sedan": 50,
        "SUV": 80,
        "Premium": 120
    }

    rate = {
        "Bike": 10,
        "Sedan": 15,
        "SUV": 20,
        "Premium": 30
    }

    fare = base[vehicle] + distance * rate[vehicle]

    # Peak hour surcharge
    if 7 <= booking_time <= 10 or 17 <= booking_time <= 21:
        fare += fare * 0.20

    # Night surcharge
    if booking_time >= 22 or booking_time < 5:
        fare += fare * 0.15

    # Passenger surcharge
    fare += (passengers - 1) * 20

    # Maximum discount = 30%
    discount = min(discount, 30)
    fare -= fare * discount / 100

    return round(fare, 2)


def assign_driver(vehicle, available):
    if not available:
        return None

    drivers = {
        "Bike": "Driver-Bike",
        "Sedan": "Driver-Sedan",
        "SUV": "Driver-SUV",
        "Premium": "Driver-Premium"
    }

    return drivers[vehicle]
