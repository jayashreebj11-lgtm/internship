from abc import ABC, abstractmethod


class Vehicle(ABC):

    @abstractmethod
    def start_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with key ignition.")


class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started with self-start button.")


class Bus(Vehicle):
    def start_engine(self):
        print("Bus engine started with heavy-duty ignition system.")


vehicle1 = Car()
vehicle2 = Bike()
vehicle3 = Bus()

vehicle1.start_engine()
vehicle2.start_engine()
vehicle3.start_engine()
