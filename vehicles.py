
class Vehicle:
    
    def __init__(self, make, model, year):
       
        self.make = make
        self.model = model
        self.year = year
        self._mileage = 0  # Protected attribute - use name mangling convention
    
    def drive(self, distance):
        """
        Drive the vehicle, increasing its mileage.
        
        Args:
            distance (float): Distance traveled in miles
            
        Returns:
            str: Confirmation message
        """
        if distance < 0:
            return "Distance cannot be negative!"
        self._mileage += distance
        return f"Drove {distance} miles. Total mileage: {self._mileage}"
    
    def get_info(self):
        """
        Get information about the vehicle.
        
        Returns:
            str: A formatted string with vehicle details
        """
        return f"{self.year} {self.make} {self.model} - Mileage: {self._mileage} miles"
    
    def __str__(self):
        """Return a readable string representation of the vehicle."""
        return self.get_info()
    
    @classmethod
    def from_string(cls, vehicle_string):
        """
        Create a Vehicle instance from a string in the format 'Make-Model-Year'.
        
        Args:
            vehicle_string (str): String in format 'Make-Model-Year' (e.g., 'Toyota-Corolla-2020')
            
        Returns:
            Vehicle: A new Vehicle instance
            
        Raises:
            ValueError: If the string format is incorrect
        """
        try:
            parts = vehicle_string.split('-')
            if len(parts) != 3:
                raise ValueError("Expected format: 'Make-Model-Year'")
            make, model, year = parts
            return cls(make, model, int(year))
        except ValueError as e:
            raise ValueError(f"Invalid vehicle string format: {e}")
    
    @property
    def mileage(self):
        """Get the current mileage (read-only property)."""
        return self._mileage


class Car(Vehicle):
    """Represents a car, extending the Vehicle base class."""
    
    vehicle_type = "Car"  # Class-level attribute
    
    def __init__(self, make, model, year, fuel_capacity):
        """
        Initialize a Car.
        
        Args:
            make (str): The vehicle manufacturer
            model (str): The vehicle model name
            year (int): The year the vehicle was made
            fuel_capacity (float): The fuel tank capacity in gallons
        """
        super().__init__(make, model, year)
        self.fuel_capacity = fuel_capacity
    
    def get_info(self):
        """
        Get information about the car, including fuel capacity.
        
        Returns:
            str: A formatted string with car details
        """
        base_info = super().get_info()
        return f"{base_info} - Fuel Capacity: {self.fuel_capacity} gallons - Type: {self.vehicle_type}"


class ElectricScooter(Vehicle):
    """Represents an electric scooter, extending the Vehicle base class."""
    
    vehicle_type = "Electric Scooter"  # Class-level attribute
    
    def __init__(self, make, model, year, battery_percentage=100):
        """
        Initialize an ElectricScooter.
        
        Args:
            make (str): The device manufacturer
            model (str): The device model name
            year (int): The year the device was made
            battery_percentage (float): Current battery percentage (0-100)
        """
        super().__init__(make, model, year)
        self.battery_percentage = max(0, min(100, battery_percentage))
    
    def drive(self, distance):
        """
        Drive the scooter, reducing battery percentage based on distance.
        
        Args:
            distance (float): Distance traveled in miles
            
        Returns:
            str: Confirmation message with battery status
        """
        if distance < 0:
            return "Distance cannot be negative!"
        
        # Assume 1 mile per 2% battery (this is a simplification)
        battery_drain = (distance / 2)
        
        if self.battery_percentage - battery_drain < 0:
            actual_distance = self.battery_percentage * 2
            self._mileage += actual_distance
            self.battery_percentage = 0
            return f"Battery depleted! Traveled {actual_distance} miles. Battery: {self.battery_percentage}%"
        
        self._mileage += distance
        self.battery_percentage -= battery_drain
        return f"Drove {distance} miles. Total mileage: {self._mileage} - Battery: {self.battery_percentage}%"
    
    def get_info(self):
        """
        Get information about the electric scooter, including battery status.
        
        Returns:
            str: A formatted string with scooter details
        """
        base_info = super().get_info()
        charging_needed = self.is_charging_required(self.battery_percentage)
        charging_status = "Charging Required" if charging_needed else "Battery OK"
        return f"{base_info} - Battery: {self.battery_percentage}% ({charging_status}) - Type: {self.vehicle_type}"
    
    @staticmethod
    def is_charging_required(battery_percentage):
        """
        Static method to determine if charging is required.
        
        Args:
            battery_percentage (float): The current battery percentage
            
        Returns:
            bool: True if battery is below 20%, False otherwise
        """
        return battery_percentage < 20


def print_vehicle_report(vehicles):
    """
    Print a report of all vehicles, demonstrating polymorphism.
    
    Args:
        vehicles (list): A list of Vehicle instances (Car, ElectricScooter, or Vehicle)
    """
    print("\n" + "="*60)
    print("VEHICLE REPORT")
    print("="*60)
    
    for i, vehicle in enumerate(vehicles, 1):
        print(f"\n{i}. {vehicle.get_info()}")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    # Example usage
    print("Vehicle Management System Demo")
    print("="*60)
    
    # Create vehicles
    vehicle1 = Vehicle("Honda", "Civic", 2019)
    car1 = Car("Toyota", "Corolla", 2020, fuel_capacity=14.5)
    scooter1 = ElectricScooter("Xiaomi", "M365", 2021, battery_percentage=85)
    
    # Create vehicle from string
    vehicle_from_string = Vehicle.from_string("Ford-Mustang-2022")
    
    # Drive them
    print("\n--- Driving Demo ---")
    print(vehicle1.drive(50))
    print(car1.drive(30))
    print(scooter1.drive(15))
    
    # Create a list of vehicles and print report
    vehicles = [vehicle1, car1, scooter1, vehicle_from_string]
    print_vehicle_report(vehicles)
    
    # Demonstrate static method
    print("\n--- Battery Charging Check ---")
    print(f"Scooter battery {scooter1.battery_percentage}%: Charging required? {ElectricScooter.is_charging_required(scooter1.battery_percentage)}")
    
    # Drain the battery to demonstrate charging required
    print(scooter1.drive(50))
    print(f"Scooter battery {scooter1.battery_percentage}%: Charging required? {ElectricScooter.is_charging_required(scooter1.battery_percentage)}")
