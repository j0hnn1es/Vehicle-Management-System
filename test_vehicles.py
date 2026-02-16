"""
Comprehensive test suite and examples for the Vehicle Management System.
Demonstrates all OOP concepts in action.
"""

from vehicles import Vehicle, Car, ElectricScooter, print_vehicle_report


def test_base_vehicle():
    """Test base Vehicle class functionality."""
    print("\n" + "="*60)
    print("TEST 1: Base Vehicle Class")
    print("="*60)
    
    # Create a vehicle
    v = Vehicle("Honda", "Civic", 2019)
    print(f"Created: {v}")
    
    # Test encapsulation (protected _mileage)
    print(f"Initial mileage: {v.mileage}")
    
    # Drive the vehicle
    print(v.drive(50))
    print(f"After driving 50 miles: {v.mileage}")
    
    # Try invalid distance
    print(v.drive(-10))


def test_car_class():
    """Test Car subclass with inheritance and overriding."""
    print("\n" + "="*60)
    print("TEST 2: Car Subclass")
    print("="*60)
    
    # Create a car with fuel capacity
    car = Car("Toyota", "Camry", 2021, fuel_capacity=15.5)
    print(f"Created: {car}")
    print(f"Vehicle type: {car.vehicle_type}")
    
    # Drive and check get_info override
    car.drive(100)
    print(f"\nAfter driving 100 miles:\n{car.get_info()}")


def test_electric_scooter():
    """Test ElectricScooter with battery management."""
    print("\n" + "="*60)
    print("TEST 3: Electric Scooter Class")
    print("="*60)
    
    # Create a scooter
    scooter = ElectricScooter("Xiaomi", "M365 Pro", 2022, battery_percentage=100)
    print(f"Created: {scooter}")
    print(f"Vehicle type: {scooter.vehicle_type}")
    
    # Drive multiple times and watch battery drain
    print("\nDriving and draining battery:")
    distances = [10, 15, 20, 10]
    for dist in distances:
        print(f"  {scooter.drive(dist)}")
    
    # Test static method for charging
    print(f"\nCharging required at {scooter.battery_percentage}%? "
          f"{ElectricScooter.is_charging_required(scooter.battery_percentage)}")
    
    # Drain more and test charging required
    scooter.drive(30)
    print(f"Vehicle info: {scooter.get_info()}")


def test_class_method_from_string():
    """Test the from_string class method factory."""
    print("\n" + "="*60)
    print("TEST 4: Class Method - from_string()")
    print("="*60)
    
    # Create vehicles from strings
    test_strings = [
        "Ford-Mustang-2022",
        "BMW-M5-2023",
        "Tesla-Model-3-2021"  # This will fail
    ]
    
    for test_str in test_strings:
        try:
            vehicle = Vehicle.from_string(test_str)
            print(f"✓ Created from '{test_str}': {vehicle}")
        except ValueError as e:
            print(f"✗ Error with '{test_str}': {e}")


def test_polymorphism():
    """Test polymorphism with print_vehicle_report."""
    print("\n" + "="*60)
    print("TEST 5: Polymorphism - Mixed Vehicle Types")
    print("="*60)
    
    # Create a diverse fleet
    vehicles = [
        Vehicle("Honda", "Civic", 2019),
        Car("Toyota", "Corolla", 2020, fuel_capacity=14.5),
        ElectricScooter("Xiaomi", "M365", 2021, battery_percentage=85),
        Car("BMW", "i4", 2023, fuel_capacity=20),
        ElectricScooter("Segway", "Ninebot", 2022, battery_percentage=45),
    ]
    
    # Drive them
    vehicles[0].drive(150)
    vehicles[1].drive(75)
    vehicles[2].drive(20)
    vehicles[3].drive(200)
    vehicles[4].drive(15)
    
    # Print report - demonstrates polymorphism
    print_vehicle_report(vehicles)


def test_property_encapsulation():
    """Test encapsulation with protected attribute."""
    print("\n" + "="*60)
    print("TEST 6: Encapsulation - Protected Attribute")
    print("="*60)
    
    vehicle = Vehicle("Volvo", "XC90", 2020)
    
    # Using the property (read-only)
    print(f"Mileage via property: {vehicle.mileage}")
    
    # Can still read _mileage directly (Python convention)
    print(f"Mileage via _mileage: {vehicle._mileage}")
    
    # Drive updates it
    vehicle.drive(100)
    print(f"After driving: {vehicle.mileage}")
    
    print("\nNote: _mileage is protected by convention. Python doesn't prevent")
    print("direct access, but the property provides a controlled interface.")


def test_battery_edge_cases():
    """Test edge cases with battery management."""
    print("\n" + "="*60)
    print("TEST 7: Battery Edge Cases")
    print("="*60)
    
    # Test battery bounds
    scooter = ElectricScooter("Test", "Model", 2023, battery_percentage=150)
    print(f"Battery with 150% input: {scooter.battery_percentage}%")
    
    scooter2 = ElectricScooter("Test", "Model", 2023, battery_percentage=-50)
    print(f"Battery with -50% input: {scooter2.battery_percentage}%")
    
    # Test driving until battery depleted
    scooter3 = ElectricScooter("Test", "Model", 2023, battery_percentage=10)
    print(f"\nStarting battery: {scooter3.battery_percentage}%")
    print(scooter3.drive(100))  # Try to drive far


if __name__ == "__main__":
    print("\n" + "#"*60)
    print("# VEHICLE MANAGEMENT SYSTEM - COMPREHENSIVE TEST SUITE")
    print("#"*60)
    
    # Run all tests
    test_base_vehicle()
    test_car_class()
    test_electric_scooter()
    test_class_method_from_string()
    test_polymorphism()
    test_property_encapsulation()
    test_battery_edge_cases()
    
    print("\n" + "#"*60)
    print("# ALL TESTS COMPLETED")
    print("#"*60 + "\n")
