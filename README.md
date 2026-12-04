# Travel & Itinerary Planner

A Python-based travel planning application that generates optimized, day-wise travel itineraries based on selected destinations, estimated travel distances, sightseeing duration, nearby food options, and accommodation.

## Features

- **Destination Selection:** Choose tourist destinations in Kochi or Munnar.
- **Route Optimization:** Finds a shorter visiting order using recursive route search for up to 8 selected places and the Nearest Neighbour algorithm for larger selections.
- **Distance Calculation:** Uses the Haversine formula with an estimated road-distance adjustment.
- **Day-wise Itinerary:** Divides selected destinations into daily plans with a maximum of 8 sightseeing hours per day.
- **Food Recommendations:** Suggests nearby breakfast, lunch, tea and dinner options.
- **Hotel Recommendations:** Finds the nearest available sample hotel.
- **Public Transport Information:** Displays transport options for the selected city.
- **Route Visualization:** Generates a route graph using Matplotlib.
- **Trip History:** Saves previously planned trips in JSON format.

## Technologies Used

- Python
- Matplotlib
- JSON
- Object-Oriented Programming (OOP)

## Concepts Implemented

- Classes and Objects
- Inheritance and Encapsulation
- Polymorphism
- Recursion and Backtracking
- Nearest Neighbour Algorithm
- Haversine Distance Formula
- Decorators and Generators
- List and Dictionary Comprehensions
- File Handling

## Project Structure

```text
Travel-Itinerary-Planner/
│
├── README.md
│
└── mini_project/
    ├── data.py
    ├── main.py
    ├── models.py
    └── planner.py
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Kutala ESHANTH/travel-itinerary-planner.git
```

### 2. Navigate to the project folder

```bash
cd travel-itinerary-planner/mini_project
```

### 3. Install the required library

```bash
pip install matplotlib
```

### 4. Run the application

```bash
python main.py
```

## Output

The application generates:
- A text file containing the planned itinerary.
- A JSON file storing trip history.
- A PNG image showing the planned route.

## Current Limitations

- Currently supports sample destinations in Kochi and Munnar.
- Location, restaurant, hotel and transport information is based on predefined sample data.
- Distance values are estimates, not live road distances.

## Future Enhancements

- Integration with real-time map services.
- Support for additional destinations.
- Live restaurant and hotel information.
- Public transport route integration.
- Interactive map-based itinerary visualization.

## Author

Kutala Eshanth
