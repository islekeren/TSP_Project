import numpy as np
from utils import calculate_route_distance, generate_random_route
import time

class ParticleSwarmTSP:
    """
    TSP solution using Particle Swarm Optimization (PSO)
    """
    
    def __init__(self, distance_matrix, n_particles=50, 
                 iterations=500, w=0.5, c1=1.5, c2=1.5, start_city=0):
        """
        Args:
            distance_matrix: Intercity distance matrix
            n_particles: Number of particles
            iterations: Maximum iterations
            w: Inertia weight
            c1: Cognitive parameter
            c2: Social parameter
            start_city: Start city index
        """
        self.distance_matrix = distance_matrix
        self.n_cities = len(distance_matrix)
        self.n_particles = n_particles
        self.iterations = iterations
        self.w = w
        self.c1 = c1
        self.c2 = c2
        self.start_city = start_city
        
        self.best_route = None
        self.best_distance = float('inf')
        self.convergence_history = []
    
    def initialize_particles(self):
        """Initialize particles"""
        particles = []
        velocities = []
        personal_best = []
        personal_best_distances = []
        
        for _ in range(self.n_particles):
            # Create random route
            route = generate_random_route(self.n_cities, self.start_city)
            particles.append(route)
            
            # Velocity - start with empty swap operations
            velocities.append([])
            
            # Personal best
            personal_best.append(route.copy())
            distance = calculate_route_distance(route, self.distance_matrix)
            personal_best_distances.append(distance)
        
        return particles, velocities, personal_best, personal_best_distances
    
    def apply_swap_sequence(self, route, swap_sequence):
        """Apply swap operations"""
        new_route = route.copy()
        for i, j in swap_sequence:
            if i != 0 and j != 0:  # Do not move the start city
                new_route[i], new_route[j] = new_route[j], new_route[i]
        return new_route
    
    def generate_swap_sequence(self, route1, route2):
        """Generate swap sequence that transforms route1 towards route2"""
        swap_sequence = []
        # Use route2 as reference and transform a copy of route1
        temp_route = route1.copy()
        
        for i in range(1, len(route1)):  # Skip the start city
            target_city = route2[i]
            if temp_route[i] != target_city:
                # Find target_city position in temp_route
                if target_city in temp_route:
                    j = temp_route.index(target_city)
                    swap_sequence.append((i, j))
                    # Swap
                    temp_route[i], temp_route[j] = temp_route[j], temp_route[i]
        
        return swap_sequence
    
    def solve(self):
        """
        Solve TSP with PSO
        """
        start_time = time.time()
        
        # Initialize particles
        particles, velocities, personal_best, personal_best_distances = \
            self.initialize_particles()
        
        # Global best
        global_best_idx = np.argmin(personal_best_distances)
        global_best = personal_best[global_best_idx].copy()
        global_best_distance = personal_best_distances[global_best_idx]
        
        print(f"\n🌊 Particle Swarm Optimization started")
        print(f"   Particles: {self.n_particles}")
        print(f"   Iterations: {self.iterations}")
        print(f"   Start City: {self.start_city}")
        
        # Record first iteration
        self.convergence_history.append(global_best_distance)
        
        for iteration in range(self.iterations):
            for i in range(self.n_particles):
                # Update velocity (swap sequences)
                # Path towards Pbest
                cognitive_component = self.generate_swap_sequence(
                    particles[i], personal_best[i]
                )
                # Path towards Gbest
                social_component = self.generate_swap_sequence(
                    particles[i], global_best
                )
                
                # Randomly select subsets of components
                
                new_velocity = []
                
                # Cognitive contribution
                if cognitive_component:
                    n_cognitive = int(self.c1 * len(cognitive_component) * np.random.random())
                    # Mevcut olandan daha fazla örneklememeyi sağla
                    n_cognitive = min(n_cognitive, len(cognitive_component))
                    if n_cognitive > 0:
                        selected_indices = np.random.choice(len(cognitive_component), size=n_cognitive, replace=False)
                        for idx in selected_indices:
                            new_velocity.append(cognitive_component[idx])
                
                # Social contribution
                if social_component:
                    n_social = int(self.c2 * len(social_component) * np.random.random())
                    # Mevcut olandan daha fazla örneklememeyi sağla
                    n_social = min(n_social, len(social_component))
                    if n_social > 0:
                        selected_indices = np.random.choice(len(social_component), size=n_social, replace=False)
                        for idx in selected_indices:
                            new_velocity.append(social_component[idx])
                
                # Update position
                particles[i] = self.apply_swap_sequence(particles[i], new_velocity)
                
                # Calculate fitness (distance)
                distance = calculate_route_distance(particles[i], self.distance_matrix)
                
                # Update personal best
                if distance < personal_best_distances[i]:
                    personal_best[i] = particles[i].copy()
                    personal_best_distances[i] = distance
                    
                    # Update global best
                    if distance < global_best_distance:
                        global_best = particles[i].copy()
                        global_best_distance = distance
            
            # Convergence history
            self.convergence_history.append(global_best_distance)
            
            # Show progress
            if iteration % 50 == 0:
                print(f"   Iteration {iteration}: Best distance = {global_best_distance:.2f}")
        
        self.best_route = global_best
        self.best_distance = global_best_distance
        
        execution_time = time.time() - start_time
        
        print(f"\n✅ PSO completed!")
        print(f"   Best distance: {self.best_distance:.2f}")
        print(f"   Execution time: {execution_time:.2f} seconds")
        
        return self.best_route, self.best_distance, execution_time
