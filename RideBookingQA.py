from RideBooking import calculate_fare, assign_driver


def test(name, function):
    try:
        function()
        print("PASS:", name)
    except Exception as e:
        print("FAIL:", name, "-", e)


# 1. Normal booking
test(
    "Normal Booking",
    lambda: calculate_fare(20, 1, "Sedan", 14, 10)
)


# 2. Peak-hour booking
test(
    "Peak Hour Booking",
    lambda: calculate_fare(20, 2, "Sedan", 18, 10)
)


# 3. Night booking
test(
    "Night Booking",
    lambda: calculate_fare(20, 1, "SUV", 23, 10)
)


# 4. Invalid distance
test(
    "Invalid Distance",
    lambda: calculate_fare(0, 1, "Sedan", 14, 10)
)


# 5. Invalid passenger count
test(
    "Invalid Passenger Count",
    lambda: calculate_fare(20, 7, "Sedan", 14, 10)
)


# 6. Unavailable driver
test(
    "Unavailable Driver",
    lambda: assign_driver("Sedan", False)
)


# 7. Maximum discount
test(
    "Maximum Discount",
    lambda: calculate_fare(20, 1, "Premium", 14, 30)
)


# 8. Multiple vehicle types
test(
    "Bike Booking",
    lambda: calculate_fare(10, 1, "Bike", 14, 10)
)

test(
    "SUV Booking",
    lambda: calculate_fare(10, 1, "SUV", 14, 10)
)

test(
    "Premium Booking",
    lambda: calculate_fare(10, 1, "Premium", 14, 10)
)


# 9. Boundary fare value
test(
    "Boundary Distance",
    lambda: calculate_fare(0.1, 1, "Bike", 14, 0)
)


# 10. Driver allocation
test(
    "Driver Allocation",
    lambda: assign_driver("Sedan", True)
)s
