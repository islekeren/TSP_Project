import pandas as pd
import numpy as np
import os

class TSPDataLoader:
    """
    Loader and processor for TSP data files
    """
    
    def __init__(self, city_file='data/cityData.txt', 
                 distance_file='data/intercityDistance.txt'):
        """
        Args:
            city_file: City coordinates file
            distance_file: Intercity distance file
        """
        # Set paths relative to the working directory or as absolute
        # Assumes running from the TSP_Project root
        self.city_file = city_file
        self.distance_file = distance_file
        self.cities = None
        self.distance_matrix = None
        
    def load_cities(self):
        """Load city coordinates"""
        if not os.path.exists(self.city_file):
            raise FileNotFoundError(f"File not found: {self.city_file}")
            
        # cityData.txt format: ID X Y (space-separated, no header)
        cities_data = []
        with open(self.city_file, 'r') as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) >= 3:
                    city_id = int(parts[0])
                    x = float(parts[1])
                    y = float(parts[2])
                    cities_data.append([city_id, x, y])
        
        self.cities = pd.DataFrame(cities_data, columns=['CityID', 'X_Coordinate', 'Y_Coordinate'])
        print(f"✓ {len(self.cities)} cities loaded")
        return self.cities
    
    def load_distances(self):
        """Load intercity distances and construct the matrix"""
        if not os.path.exists(self.distance_file):
            raise FileNotFoundError(f"File not found: {self.distance_file}")

        if self.cities is None:
            self.load_cities()
            
        n_cities = len(self.cities)
        
        # intercityDistance.txt format: full distance matrix (space-separated)
        # Each row contains distances to all other cities
        distance_rows = []
        with open(self.distance_file, 'r') as f:
            for line in f:
                # Clean spaces and split numbers
                parts = line.strip().split()
                if parts:
                    row = [float(val) for val in parts]
                    distance_rows.append(row)
        
        self.distance_matrix = np.array(distance_rows)
        
        # Validate matrix shape
        if self.distance_matrix.shape[0] != n_cities or self.distance_matrix.shape[1] != n_cities:
            print(f"⚠ Warning: Distance matrix shape ({self.distance_matrix.shape}) does not match number of cities ({n_cities})")
            # Trim matrix to the number of cities (if larger)
            if self.distance_matrix.shape[0] >= n_cities and self.distance_matrix.shape[1] >= n_cities:
                self.distance_matrix = self.distance_matrix[:n_cities, :n_cities]
        
        print(f"✓ Distance matrix created ({self.distance_matrix.shape[0]}x{self.distance_matrix.shape[1]})")
        return self.distance_matrix
    
    def get_city_coordinates(self):
        """Return city coordinates as a NumPy array"""
        if self.cities is None:
            return None
        return self.cities[['X_Coordinate', 'Y_Coordinate']].values
