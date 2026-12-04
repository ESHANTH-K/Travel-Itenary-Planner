# planner.py - main logic of the trip planner
import json
import time
from datetime import date

import matplotlib.pyplot as plt

import data
from models import Spot, Place, Restaurant, Hotel

MAX_HOURS = 8    # hours of sightseeing in one day


class CityNotFoundError(Exception):
    # our own exception
    pass


def timer(func):
    # decorator - prints how much time a function took
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print("(%s took %.4f seconds)" % (func.__name__, time.time() - start))
        return result
    return wrapper


class TripPlanner:
    def __init__(self, start, city, days):
        city = city.strip().lower()
        if city not in data.places:
            raise CityNotFoundError("'%s' is not in the data" % city)
        self.start = start
        self.city = city
        self.days = days
        self.centre = data.centre[city]

        # dictionary comprehension and list comprehensions
        self.places = {name: Place.from_data(name, d) for name, d in data.places[city].items()}
        self.restaurants = [Restaurant(*f) for f in data.food[city]]
        self.hotels = [Hotel(*h) for h in data.hotels[city]]

        self.plan = []        # list of days, each day is a list of places
        self.left_out = []
        self.days_needed = 0
        self.best_dist = 0
        self.best_route = []

    def place_names(self):
        return list(self.places.keys())

    def choose(self, numbers):
        names = self.place_names()
        numbers = sorted(set(numbers))    # set removes repeated numbers
        chosen = []
        for n in numbers:
            if n < 1 or n > len(names):
                raise ValueError("place number %d is not in the list" % n)
            chosen.append(names[n - 1])
        return chosen

    # ---------- route ----------
    def find_best(self, current, left, so_far, route):
        # recursion: try every place as the next one, keep the shortest route
        if len(left) == 0:
            if so_far < self.best_dist:
                self.best_dist = so_far
                self.best_route = route
            return
        for p in left:
            d = so_far + current.distance_to(p)
            if d >= self.best_dist:
                continue    # already longer than the best route, skip
            remaining = [x for x in left if x != p]
            self.find_best(p, remaining, d, route + [p])

    @timer
    def make_route(self, selected):
        centre = Spot("centre", self.centre[0], self.centre[1])
        if len(selected) <= 8:
            self.best_dist = 999999
            self.best_route = []
            self.find_best(centre, selected, 0, [])
            return self.best_route

        # more than 8 places is slow for recursion, so use nearest neighbour
        route = []
        current = centre
        left = list(selected)
        while len(left) > 0:
            nearest = min(left, key=lambda p: current.distance_to(p))
            route.append(nearest)
            left.remove(nearest)
            current = nearest
        return route

    def split_days(self, route):
        # generator - gives one day at a time
        today = []
        used = 0
        for p in route:
            if len(today) > 0:
                need = p.hours + Spot.travel_hours(today[-1].distance_to(p))
            else:
                need = p.hours
            if used + need > MAX_HOURS and len(today) > 0:
                yield today
                today = []
                used = 0
                need = p.hours
            today.append(p)
            used = used + need
        if len(today) > 0:
            yield today

    def build(self, names):
        selected = [self.places[n] for n in names]
        route = self.make_route(selected)
        all_days = list(self.split_days(route))
        self.days_needed = len(all_days)
        self.plan = all_days[:self.days]
        self.left_out = []
        for d in all_days[self.days:]:
            self.left_out = self.left_out + d

    # ---------- food and hotel ----------
    def nearest_food(self, spot, meal):
        options = list(filter(lambda r: r.meal == meal, self.restaurants))
        best = min(options, key=lambda r: r.distance_to(spot))
        return best, spot.distance_to(best)

    def nearest_hotel(self, spot):
        best = min(self.hotels, key=lambda h: h.distance_to(spot))
        return best, spot.distance_to(best)

    # ---------- output ----------
    def get_text(self):
        lines = []
        lines.append("Trip: %s -> %s for %d days" % (self.start, self.city.title(), self.days))

        if len(self.left_out) > 0:
            lines.append("")
            lines.append("All the places cannot be covered in %d days." % self.days)
            lines.append("Days needed for all places: %d" % self.days_needed)
            lines.append("Places left out: " + ", ".join([p.name for p in self.left_out]))
            lines.append("The places that can be visited are given below.")

        count = 1
        for i, day in enumerate(self.plan, start=1):
            lines.append("")
            lines.append("---------- DAY %d ----------" % i)
            first = day[0]
            middle = day[len(day) // 2]
            last = day[-1]

            f, d = self.nearest_food(first, "breakfast")
            lines.append("Breakfast : %s (%.1f km from first place)" % (f.name, d))

            for j, p in enumerate(day):
                if j == 0:
                    lines.append("%d. %s" % (count, p.info()))
                else:
                    km = day[j - 1].distance_to(p)
                    lines.append("%d. %s - %.1f km from previous place" % (count, p.info(), km))
                count += 1
                if p == middle:
                    f, d = self.nearest_food(middle, "lunch")
                    lines.append("   Lunch : %s (%.1f km away)" % (f.name, d))

            f, d = self.nearest_food(last, "tea")
            lines.append("Tea stall : %s (%.1f km from last place)" % (f.name, d))
            f, d = self.nearest_food(last, "dinner")
            lines.append("Dinner    : %s (%.1f km from last place)" % (f.name, d))
            h, d = self.nearest_hotel(last)
            lines.append("Hotel     : %s (%.1f km from last place)" % (h.info(), d))

        lines.append("")
        lines.append("Public transport in " + self.city.title() + ":")
        for t in data.transport[self.city]:
            lines.append("- " + t)
        return lines

    # ---------- file handling ----------
    def save(self, lines):
        filename = "trip_" + self.city + ".txt"
        with open(filename, "w") as f:
            for line in lines:
                f.write(line + "\n")

        # keep a history of all trips in a json file
        try:
            with open("history.json", "r") as f:
                history = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            history = []
        visited = []
        for day in self.plan:
            for p in day:
                visited.append(p.name)
        history.append({"date": str(date.today()), "from": self.start,
                        "to": self.city, "days": self.days, "places": visited})
        with open("history.json", "w") as f:
            json.dump(history, f, indent=2)
        return filename

    # ---------- graph ----------
    def draw_graph(self, show=False):
        colors = ["blue", "red", "green", "orange", "purple"]
        count = 1
        for i, day in enumerate(self.plan):
            xs = [p.lon for p in day]
            ys = [p.lat for p in day]
            plt.plot(xs, ys, "o-", color=colors[i % 5], label="Day " + str(i + 1))
            for p in day:
                plt.text(p.lon, p.lat, " " + str(count) + ". " + p.name, fontsize=8)
                count += 1
        plt.title("Route map - " + self.city.title())
        plt.xlabel("longitude")
        plt.ylabel("latitude")
        plt.legend()
        plt.grid(True)
        plt.savefig("route.png")
        if show:
            plt.show()
        plt.close()
