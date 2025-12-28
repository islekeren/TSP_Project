import numpy as np

def calculate_route_distance(route, distance_matrix):
    """
    Calculate the total distance for a given route
    
    Args:
        route: Order of city IDs [0, 3, 1, 4, 2, 0]
        distance_matrix: Intercity distance matrix
    
    Returns:
        total_distance: Total route distance
    """
    total_distance = 0
    
    for i in range(len(route) - 1):
        city_from = route[i]
        city_to = route[i + 1]
        total_distance += distance_matrix[city_from][city_to]
    
    # Return from last city to the start
    total_distance += distance_matrix[route[-1]][route[0]]
    
    return total_distance


def generate_random_route(n_cities, start_city=0):
    """
    Generate a random route
    
    Args:
        n_cities: Total number of cities
        start_city: Start city ID
    
    Returns:
        route: Random route array
    """
    # Shuffle all cities except the start city
    other_cities = [i for i in range(n_cities) if i != start_city]
    np.random.shuffle(other_cities)
    
    # Put the start city at the beginning
    route = [start_city] + other_cities
    
    return route


def is_valid_route(route, n_cities):
    """
    Check if a route is valid
    
    Args:
        route: Route to check
        n_cities: Total number of cities
    
    Returns:
        bool: True if valid
    """
    # Each city must appear exactly once
    return len(route) == n_cities and len(set(route)) == n_cities
