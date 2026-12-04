# data.py - sample data for the planner
# Note: names and locations are approximate (sample data for the demo).
# A real project would get this from Google Maps / OpenStreetMap.

# city centre (latitude, longitude)
centre = {
    "kochi": (9.9816, 76.2999),
    "munnar": (10.0889, 77.0595),
}

# place name: (latitude, longitude, hours needed, rating)
places = {
    "kochi": {
        "Chinese Fishing Nets": (9.9663, 76.2418, 0.75, 4.4),
        "St. Francis Church": (9.9640, 76.2432, 0.5, 4.3),
        "Mattancherry Palace": (9.9583, 76.2596, 1, 4.2),
        "Jew Town": (9.9572, 76.2593, 1, 4.3),
        "Marine Drive": (9.9779, 76.2750, 1, 4.3),
        "Bolgatty Palace": (9.9895, 76.2628, 1.5, 4.1),
        "Lulu Mall": (10.0270, 76.3084, 2, 4.5),
        "Hill Palace Museum": (9.9488, 76.3563, 1.5, 4.2),
        "Cherai Beach": (10.1424, 76.1778, 2, 4.2),
    },
    "munnar": {
        "Tea Museum": (10.0950, 77.0640, 1, 4.2),
        "Attukad Waterfalls": (10.0560, 77.0200, 1, 4.2),
        "Eravikulam National Park": (10.1690, 77.0600, 2.5, 4.6),
        "Mattupetty Dam": (10.1058, 77.1230, 1, 4.2),
        "Echo Point": (10.1280, 77.1830, 0.75, 4.0),
        "Top Station": (10.1230, 77.2330, 1.25, 4.4),
        "Pothamedu View Point": (10.0650, 77.0700, 0.75, 4.1),
    },
}

# food: (name, latitude, longitude, meal)
food = {
    "kochi": [
        ("Kashi Art Cafe", 9.9650, 76.2425, "breakfast"),
        ("Appam stall Fort Kochi", 9.9655, 76.2440, "breakfast"),
        ("Udupi hotel Edappally", 10.0250, 76.3065, "breakfast"),
        ("Tripunithura mess", 9.9500, 76.3540, "breakfast"),
        ("Kayees Biriyani", 9.9585, 76.2595, "lunch"),
        ("Kerala meals hotel Marine Drive", 9.9768, 76.2780, "lunch"),
        ("Lulu food court", 10.0272, 76.3080, "lunch"),
        ("Cherai seafood shack", 10.1410, 76.1785, "lunch"),
        ("Tripunithura mess", 9.9500, 76.3540, "lunch"),
        ("Fort Kochi seafood restaurant", 9.9648, 76.2438, "dinner"),
        ("Kerala meals hotel Marine Drive", 9.9768, 76.2780, "dinner"),
        ("Lulu food court", 10.0272, 76.3080, "dinner"),
        ("Cherai seafood shack", 10.1410, 76.1785, "dinner"),
        ("Tea stall Fort Kochi", 9.9665, 76.2415, "tea"),
        ("Tea stall Jew Town", 9.9574, 76.2590, "tea"),
        ("Tea stall Marine Drive", 9.9782, 76.2753, "tea"),
        ("Tea stall Cherai", 10.1430, 76.1770, "tea"),
        ("Tea stall Tripunithura", 9.9492, 76.3550, "tea"),
    ],
    "munnar": [
        ("Saravana Bhavan", 10.0890, 77.0602, "breakfast"),
        ("Tea stall near Tea Museum", 10.0950, 77.0645, "breakfast"),
        ("Saravana Bhavan", 10.0890, 77.0602, "lunch"),
        ("Rajamalai canteen", 10.1685, 77.0610, "lunch"),
        ("Mattupetty hotel", 10.1050, 77.1215, "lunch"),
        ("Top Station dhaba", 10.1240, 77.2340, "lunch"),
        ("Saravana Bhavan", 10.0890, 77.0602, "dinner"),
        ("Mattupetty hotel", 10.1050, 77.1215, "dinner"),
        ("Tea stall Attukad", 10.0565, 77.0205, "tea"),
        ("Tea stall Mattupetty", 10.1062, 77.1236, "tea"),
        ("Tea stall Echo Point", 10.1285, 77.1835, "tea"),
        ("Tea stall Top Station", 10.1232, 77.2338, "tea"),
    ],
}

# hotels: (name, latitude, longitude, price per night in Rs - approximate)
hotels = {
    "kochi": [
        ("Fort Kochi Homestay", 9.9645, 76.2452, 1800),
        ("Brunton Boatyard", 9.9654, 76.2427, 10000),
        ("Hotel Abad Plaza", 9.9706, 76.2896, 4500),
        ("Ernakulam Lodge", 9.9815, 76.2850, 1500),
        ("Edappally Hotel", 10.0250, 76.3090, 3500),
        ("Cherai Beach Resort", 10.1400, 76.1790, 4000),
    ],
    "munnar": [
        ("Munnar Homestay", 10.0890, 77.0580, 1500),
        ("Tea County", 10.0870, 77.0570, 4500),
        ("Pothamedu Resort", 10.0640, 77.0690, 9000),
        ("Mattupetty Resort", 10.1000, 77.0900, 4000),
    ],
}

# public transport available in each city
transport = {
    "kochi": [
        "Kochi Metro (Aluva to Tripunithura) - stops near Lulu Mall, Maharaja's College, Tripunithura",
        "Ferry / water metro from Ernakulam to Fort Kochi, Mattancherry and Bolgatty",
        "City buses and autos are available, Cherai has fewer buses",
    ],
    "munnar": [
        "No metro. KSRTC buses from Munnar bus stand to Mattupetty, Echo Point, Top Station (few trips)",
        "Autos, taxis and jeeps are the main way to travel",
        "Eravikulam: forest department shuttle bus inside the park",
    ],
}
