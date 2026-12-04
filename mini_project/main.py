# main.py - run this file to start the planner
import json

from planner import TripPlanner, CityNotFoundError


def new_trip():
    start = input("Starting location: ")
    city = input("Destination (kochi / munnar): ")
    days = int(input("How many days: "))

    trip = TripPlanner(start, city, days)

    names = trip.place_names()
    print("\nPlaces in", trip.city.title())
    for i, name in enumerate(names, start=1):
        print(i, name)
    numbers = [int(x) for x in input("Enter place numbers to visit (example 1,3,5): ").split(",")]

    chosen = trip.choose(numbers)
    trip.build(chosen)

    lines = trip.get_text()
    print()
    for line in lines:
        print(line)

    filename = trip.save(lines)
    print("\nItinerary saved in", filename)

    show = input("Show route graph? (y/n): ")
    trip.draw_graph(show == "y")
    print("Route graph saved as route.png")


def show_history():
    try:
        with open("history.json", "r") as f:
            history = json.load(f)
    except FileNotFoundError:
        print("No trips saved yet")
        return
    for i, t in enumerate(history, start=1):
        print("%d. %s: %s -> %s, %d days" % (i, t["date"], t["from"], t["to"], t["days"]))
        print("   places:", ", ".join(t["places"]))


while True:
    print("\n---- Travel and Itinerary Planner ----")
    print("1. Plan a new trip")
    print("2. View saved trips")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        try:
            new_trip()
        except CityNotFoundError as e:
            print("Sorry,", e)
        except ValueError as e:
            print("Wrong input:", e)
        finally:
            print("-------------------------------------")
    elif choice == "2":
        show_history()
    elif choice == "3":
        print("Thank you")
        break
    else:
        print("Please enter 1, 2 or 3")
