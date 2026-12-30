from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start_engine(self):
        'Write your start engine method'

    @abstractmethod
    def stop_engine(self):
        'Write your stop engine method'

class Car(Vehicle):

    def __init__(self, max_speed, current_speed):
        self.max_speed = max_speed
        self.current_speed = current_speed

    def start_engine(self):
        return 'car started'

    def stop_engine(self):
        return 'car stopped'

class SportCar(Car):

    def __init__(self, max_speed, current_speed):
        super().__init__(max_speed, current_speed)

    def start_engine(self):
        
        print(super().start_engine())
        
        print(f'max speed : {self.max_speed}')

    def stop_engine(self):
        
        print(super().stop_engine())
        
        self.current_speed = 0

s1 = SportCar(260, 100)

s1.start_engine()

s1.stop_engine()
