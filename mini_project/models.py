# models.py - classes used in the project
import math


class Spot:
    # base class: anything that has a name and a location
    total = 0    # class variable, counts how many objects are created

    def __init__(self, name, lat, lon):
        self.name = name
        self.lat = lat
        self.lon = lon
        Spot.total += 1

    def distance_to(self, other):
        # haversine formula, gives straight line distance in km
        lat1 = math.radians(self.lat)
        lat2 = math.radians(other.lat)
        d_lat = lat2 - lat1
        d_lon = math.radians(other.lon - self.lon)
        a = math.sin(d_lat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(d_lon / 2) ** 2
        km = 2 * 6371 * math.asin(math.sqrt(a))
        return km * 1.3    # multiplied by 1.3 because roads are not straight

    @staticmethod
    def travel_hours(km, speed=30):
        # average speed is taken as 30 km/h
        return km / speed

    def info(self):
        return self.name

    def __str__(self):
        return self.info()


class Place(Spot):
    # a tourist place (inherits Spot)
    def __init__(self, name, lat, lon, hours, rating):
        super().__init__(name, lat, lon)
        self.hours = hours
        self.__rating = rating      # private variable

    def get_rating(self):
        return self.__rating

    @classmethod
    def from_data(cls, name, d):
        # d is a tuple (lat, lon, hours, rating)
        return cls(name, d[0], d[1], d[2], d[3])

    def info(self):
        return "%s (%.1f hours, rating %s)" % (self.name, self.hours, self.__rating)


class Restaurant(Spot):
    # restaurant / tea stall
    def __init__(self, name, lat, lon, meal):
        super().__init__(name, lat, lon)
        self.meal = meal

    def info(self):
        return "%s [%s]" % (self.name, self.meal)


class Hotel(Spot):
    def __init__(self, name, lat, lon, price):
        super().__init__(name, lat, lon)
        self.price = price

    def info(self):
        return "%s - Rs %d per night" % (self.name, self.price)
