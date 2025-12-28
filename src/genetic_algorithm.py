import numpy as np
from utils import calculate_route_distance, generate_random_route
import time

class GeneticAlgorithmTSP:
    """
    TSP solution using Genetic Algorithm
    """
    
    def __init__(self, distance_matrix, population_size=100, 
                 generations=500, mutation_rate=0.01, 
                 crossover_rate=0.9, start_city=0):
        """
        Args:
            distance_matrix: Intercity distance matrix
            population_size: Population size
            generations: Maximum number of generations
            mutation_rate: Mutation rate (0.01 = 1%)
            crossover_rate: Crossover rate (0.9 = 90%)
            start_city: Start city index
        """
        self.distance_matrix = distance_matrix
        self.n_cities = len(distance_matrix)
        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.start_city = start_city
        
        # For results
        self.best_route = None
        self.best_distance = float('inf')
        self.convergence_history = []
        
    def initialize_population(self):
        """Create a random initial population"""
        population = []
        for _ in range(self.population_size):
            route = generate_random_route(self.n_cities, self.start_city)
            population.append(route)
        return population
    
    def fitness(self, route):
        """
        Fitness function (to be maximized)
        Shorter distance = better fitness
        """
        distance = calculate_route_distance(route, self.distance_matrix)
        # Prevent divide by zero
        return 1.0 / (distance + 1e-6)
    
    def selection(self, population, fitnesses):
        """
        Tournament Selection - select the best individuals
        """
        tournament_size = 5
        selected = []
        
        for _ in range(len(population)):
            # Select random individuals
            tournament_indices = np.random.choice(
                len(population), tournament_size, replace=False
            )
            tournament_fitnesses = [fitnesses[i] for i in tournament_indices]
            
            # Choose the one with the best fitness
            winner_index = tournament_indices[
                np.argmax(tournament_fitnesses)
            ]
            selected.append(population[winner_index].copy())
        
        return selected
    
    def order_crossover(self, parent1, parent2):
        """
        Order Crossover (OX) - crossover suitable for TSP
        """
        if np.random.random() > self.crossover_rate:
            return parent1.copy(), parent2.copy()
        
        size = len(parent1)
        
        # Choose two random points (start from 1 since index 0 is the start city)
        if size > 2:
            start, end = sorted(np.random.choice(range(1, size), 2, replace=False))
        else:
            return parent1.copy(), parent2.copy() # Not enough cities
        
        # Child 1
        child1 = [-1] * size
        child1[0] = self.start_city  # Start city fixed
        child1[start:end] = parent1[start:end]
        
        # Add missing cities from parent2
        pointer = end
        for city in parent2:
            if city not in child1:
                if pointer >= size:
                    pointer = 1  # Skip the start city
                child1[pointer] = city
                pointer += 1
        
        # Child 2 (similarly)
        child2 = [-1] * size
        child2[0] = self.start_city
        child2[start:end] = parent2[start:end]
        
        pointer = end
        for city in parent1:
            if city not in child2:
                if pointer >= size:
                    pointer = 1
                child2[pointer] = city
                pointer += 1
        
        return child1, child2
    
    def swap_mutation(self, route):
        """
        Swap Mutation - swap two cities
        """
        if np.random.random() < self.mutation_rate:
            # Pick two cities excluding the start city
            if len(route) > 2:
                idx1, idx2 = np.random.choice(range(1, len(route)), 2, replace=False)
                route[idx1], route[idx2] = route[idx2], route[idx1]
        
        return route
    
    def solve(self):
        """
        Solve TSP with the Genetic Algorithm
        
        Returns:
            best_route: Best route
            best_distance: Shortest distance
            execution_time: Execution time
        """
        start_time = time.time()
        
        # Initial population
        population = self.initialize_population()
        
        print(f"\n🧬 Genetic Algorithm started")
        print(f"   Population: {self.population_size}")
        print(f"   Generations: {self.generations}")
        print(f"   Start City: {self.start_city}")
        
        # Find the initial best
        initial_distances = [calculate_route_distance(r, self.distance_matrix) for r in population]
        best_idx = np.argmin(initial_distances)
        self.best_route = population[best_idx].copy()
        self.best_distance = initial_distances[best_idx]
        self.convergence_history.append(self.best_distance)

        for generation in range(self.generations):
            # Compute fitnesses
            fitnesses = [self.fitness(route) for route in population]
            
            # Find the best individual (max fitness = min distance)
            best_idx = np.argmax(fitnesses)
            best_route_gen = population[best_idx]
            best_distance_gen = calculate_route_distance(
                best_route_gen, self.distance_matrix
            )
            
            # Update the global best
            if best_distance_gen < self.best_distance:
                self.best_distance = best_distance_gen
                self.best_route = best_route_gen.copy()
            
            # Convergence history
            self.convergence_history.append(self.best_distance)
            
            # Show progress
            if generation % 50 == 0:
                print(f"   Generation {generation}: Best distance = {self.best_distance:.2f}")
            
            # Selection
            selected = self.selection(population, fitnesses)
            
            # Create new generation
            new_population = []
            for i in range(0, len(selected), 2):
                parent1 = selected[i]
                parent2 = selected[i + 1] if i + 1 < len(selected) else selected[0]
                
                # Crossover
                child1, child2 = self.order_crossover(parent1, parent2)
                
                # Mutation
                child1 = self.swap_mutation(child1)
                child2 = self.swap_mutation(child2)
                
                new_population.extend([child1, child2])
            
            population = new_population[:self.population_size]
        
        execution_time = time.time() - start_time
        
        print(f"\n✅ Genetic Algorithm completed!")
        print(f"   Best distance: {self.best_distance:.2f}")
        print(f"   Execution time: {execution_time:.2f} seconds")
        
        return self.best_route, self.best_distance, execution_time
