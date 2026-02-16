# Vehicle Management System

A comprehensive object-oriented Python project demonstrating core OOP concepts including inheritance, encapsulation, polymorphism, and class methods.

## Project Structure

- `vehicles.py` - Main module containing all vehicle classes and logic
- `README.md` - Project documentation (this file)

## Features

### Base Class: Vehicle

The foundation for all vehicle types with the following capabilities:

**Attributes:**

- `make` - Vehicle manufacturer
- `model` - Vehicle model name  
- `year` - Year manufactured
- `_mileage` (protected) - Current mileage (encapsulated)

**Methods:**

- `drive(distance)` - Increases mileage by the specified distance
- `get_info()` - Returns formatted vehicle information
- `__str__()` - Readable string representation
- `mileage` (property) - Read-only access to protected _mileage
- `from_string(vehicle_string)` - Class method to create instances from "Make-Model-Year" strings

### Subclass: Car

Specialized vehicle representing automobiles.

**Additional Features:**

- `fuel_capacity` - Tank capacity in gallons
- `vehicle_type = "Car"` - Class-level attribute
- Overridden `get_info()` - Includes fuel capacity in output

### Subclass: ElectricScooter  

Specialized vehicle representing electric scooters.

**Additional Features:**

- `battery_percentage` - Current battery charge (0-100%)
- `vehicle_type = "Electric Scooter"` - Class-level attribute
- Overridden `drive(distance)` - Reduces battery percentage (1 mile ≈ 2% battery)
- `is_charging_required(battery_percentage)` - Static method returns `True` if battery < 20%

### Polymorphism

- `print_vehicle_report(vehicles)` - Function that accepts a list of any vehicle type and calls `get_info()` on each, demonstrating polymorphic behavior

## Running the Project

Execute the main module to see a complete demonstration:

```bash
python vehicles.py
```

### Example Output

The demo will show:

1. Vehicle creation (including from string format)
2. Driving operations with mileage/battery updates
3. A comprehensive vehicle report using polymorphism
4. Battery charging status checks

## Key OOP Concepts Demonstrated

✅ **Inheritance** - Car and ElectricScooter extend Vehicle  
✅ **Encapsulation** - Protected _mileage attribute with property accessor  
✅ **Polymorphism** - Different vehicle types implement same get_info() interface  
✅ **Class Methods** - from_string() factory method  
✅ **Static Methods** - is_charging_required() utility function  
✅ **Class Attributes** - vehicle_type defined at class level  
✅ **Method Overriding** - Subclasses override drive() and get_info()  

## Usage Examples

```python
from vehicles import Vehicle, Car, ElectricScooter, print_vehicle_report

# Create a basic vehicle
v = Vehicle("Honda", "Civic", 2019)
v.drive(50)
print(v.get_info())  # Output: 2019 Honda Civic - Mileage: 50 miles

# Create a car
car = Car("Toyota", "Camry", 2021, fuel_capacity=15)
car.drive(100)
print(car.get_info())  # Includes fuel capacity

# Create an electric scooter
scooter = ElectricScooter("Xiaomi", "M365", 2022, battery_percentage=100)
scooter.drive(20)  # Drains battery
print(scooter.get_info())  # Includes battery and charging status

# Create from string
v2 = Vehicle.from_string("Ford-Mustang-2020")

# Generate report (polymorphism)
vehicles = [v, car, scooter, v2]
print_vehicle_report(vehicles)

# Check if charging is needed
if ElectricScooter.is_charging_required(scooter.battery_percentage):
    print("Scooter needs charging!")
```

## Requirements

- Python 3.6+
- No external dependencies

## License

This is an educational project demonstrating OOP concepts.
