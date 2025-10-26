
from datetime import datetime
class Vehicle:
    def __init__(self,vehicle_type,vehicle_number):
        self.vehicle_type = vehicle_type
        self.vehicle_number = vehicle_number

class User:
    def __init__(self,name):
        self.name = name 
   
class ParkingManager:
    def __init__(self):
        self.vehicle_to_spot = {}
        self.parking_floor = []
        
    def addParkingSpot(self,parking_spot):
        self.parking_floor.append(parking_spot)
        
    def removeParkingSpot(self,parking_spot):
        self.parking_floor.remove(parking_spot)
        
    def availableParkingSpot(self):
        available_parking_spot = 0
        for parking_spot in self.parking_floor:
            if parking_spot.is_available :
                available_parking_spot += 1
        return available_parking_spot
    
    def parkvehicle(self,vehicle):
        for parking_spot in self.parking_floor:
            if parking_spot.is_available and parking_spot.parking_spot_type == vehicle.vehicle_type:
                parked_spot = parking_spot.reserve(parking_spot)
                self.vehicle_to_spot[vehicle.vehicle_number] = parked_spot
                return True
        return False

    def unparkVehicle(self, vehicle):
        print(f"\nTrying to unpark vehicle {vehicle.vehicle_number}...")
        if vehicle.vehicle_number not in self.vehicle_to_spot:
            print("Vehicle not found in the parking system.")
            return
        
        spot = self.vehicle_to_spot[vehicle.vehicle_number]
        
        total_fare = spot.calculateFare()
        print(f"Total fare for {vehicle.vehicle_number}: Rs {total_fare:.2f}")
        
        # call payment method 3rd party (mocked)
        print(f"Payment successful for vehicle {vehicle.vehicle_number}. Spot ID {spot.id} is now free.")
        
        spot.unreserve()
        del self.vehicle_to_spot[vehicle.vehicle_number]

    # def unparkvehicle(self,vehicle):
    #     parking_spot = self.vehicle_to_spot[vehicle.vehicle_number]
    #     total_fair = parking_spot.calculateFair(parking_spot)
    #     # call payment method 3rd party:
    #     print("paid {total_fair} for {parking_spot} by {vehicle.vehicle_number}")
    #     parking_spot.unreserve(parking_spot)
    
class ParkingSpot:
    def __init__(self,spot_type,perHourPrice):
        self.id = 0
        self.parking_spot_type = spot_type
        self.in_time = 0
        self.is_available = True
        self.per_hour_price = perHourPrice
        self.vehicle = None
    
    def reserve(self,vehicle):
        self.vehicle = vehicle
        self.in_time = datetime.now()
        self.is_available = False
        return self
       
    def unreserve(self):
        self.vehicle = None
        self.in_time = 0
        self.is_available = True
        return True
    
    def calculateFare(self):
        if not self.in_time:
            return 0
        total_time = datetime.now()-self.in_time
        hours = total_time.total_seconds()/3600
        
        return self.per_hour_price * hours
        
def main():
    parking_manager = ParkingManager()

    spot_1 = ParkingSpot("car",10)
    spot_2 = ParkingSpot("bike",7)
    spot_3 = ParkingSpot("buss",25)

    parking_manager.addParkingSpot(spot_1)
    parking_manager.addParkingSpot(spot_2)
    parking_manager.addParkingSpot(spot_3)

    usr_1 = User("gaurav")
    v_1 = Vehicle("bike","MH-01-4362")
    v_2 = Vehicle("car","MH-01-4362")

    parking_manager.parkvehicle(v_1)
    parking_manager.parkvehicle(v_2)

    print("Available spots:", parking_manager.availableParkingSpot())

    parking_manager.unparkVehicle(v_1)

    print("Available spots:", parking_manager.availableParkingSpot())

main()