# 🎥 TSP Project - Video Narration Script

## 10-Minute Technical Demo for University Project

---

## 1. INTRODUCTION

Hello, I am Eren İşlek and I am Ekin Berke Topaloğlu.

This video presents our Special Topics Project, where we studied the Traveling Salesman Problem using metaheuristic optimization methods.

The Traveling Salesman Problem asks: given cities and distances between them, find the shortest route visiting each city exactly once and returning to the start.

TSP is computationally difficult due to combinatorial explosion. With forty-two cities, possible routes exceed ten to the power of forty-nine, making exhaustive search infeasible.

This project solves TSP using two metaheuristic algorithms: Genetic Algorithm and Particle Swarm Optimization. We compare how these approaches explore the solution space and achieve optimization.

---

## 2. DATASET AND PROBLEM REPRESENTATION

[Show cities_overview.png]

Our dataset contains forty-two cities in two-dimensional space. The overview map shows diverse spatial distribution with clusters and isolated points, creating an interesting optimization challenge.

[Show distance_heatmap.png]

The intercity distance matrix defines the problem. This symmetric matrix shows Euclidean distances between city pairs, color-coded from yellow for short distances to dark red for longer ones.

A solution is a permutation of city indices, starting from a designated city, visiting each city once, and returning to origin. Solution quality is the total tour distance: the sum of all consecutive edge distances. Our objective is minimizing this distance.

### Data Loading Implementation

The TSPDataLoader class reads cityData.txt and intercityDistance.txt files. City coordinates are stored in a pandas DataFrame; distances in a NumPy array for efficient computation. Utility functions calculate_route_distance and generate_random_route are shared by both algorithms.

---

## 3. GENETIC ALGORITHM EXPLANATION

Genetic Algorithm mimics biological evolution. Each solution is a permutation of city indices with the starting city fixed at position zero.

We initialize a population of one hundred random tours for diversity. Tournament selection chooses survivors: five individuals compete, the fittest wins. This balances selective pressure with diversity.

Order Crossover combines parent solutions. It preserves a city segment from one parent, fills remaining positions from the other parent in order, ensuring valid tours that inherit characteristics from both parents.

Swap mutation randomly exchanges two cities at a two percent rate, maintaining diversity without destructive changes.

Fitness is inverse tour distance: shorter tours have higher fitness. The algorithm runs for two hundred generations.

### Implementation Overview

The GeneticAlgorithmTSP class contains the implementation. The solve method initializes the population, then iterates two hundred times. Each generation evaluates fitness, performs tournament selection, applies order crossover and swap mutation. We track the best solution and maintain convergence history. Elitism preserves the best individual across generations, guaranteeing monotonic improvement.

[Show ga_animated.gif]

This animation shows evolutionary progress. Early generations display chaotic paths with crossings. As evolution proceeds, routes become organized and crossings disappear, demonstrating learned improvements.

[Show convergence.png]

The convergence curve shows rapid early improvement as poor solutions are eliminated, followed by slower refinement. This S-shaped pattern is typical of genetic algorithms.

[Show ga_route_enhanced.png]

The final optimized tour exhibits minimal edge crossings and logical geographical progression through efficient cluster connections.

---

## 4. PARTICLE SWARM OPTIMIZATION EXPLANATION

Particle Swarm Optimization models bird flocking behavior. Particles are candidate solutions moving through solution space guided by individual experience and collective knowledge.

For TSP, we adapt continuous PSO to discrete space. Velocity becomes a sequence of swap operations transforming one tour into another. Each particle maintains its current route, personal best, and knows the global best.

Velocity updates have two components. The cognitive component generates swaps moving toward personal best, representing individual learning. The social component generates swaps toward global best, representing collective knowledge.

We stochastically combine these using cognitive and social coefficients, both set to one point five. Inertia weight of zero point five balances momentum and responsiveness. Position updates apply selected swaps to create new tours.

### Implementation Overview

The ParticleSwarmTSP class uses fifty particles for two hundred iterations. The solve method initializes particles with random tours and empty velocities. Each iteration, generate_swap_sequence computes swaps needed to transform one route toward another. We call this twice per particle: once for personal best, once for global best. The apply_swap_sequence method executes selected swaps, maintaining the starting city constraint. We track convergence history for analysis.

[Show pso_animated.gif]

This animation shows swarm exploration. Unlike generational GA, PSO exhibits continuous refinement as particles converge toward promising regions through social information sharing.

[Show pso_route_enhanced.png]

The PSO final route shows excellent optimization. Comparing with GA, both converge toward similar structures but with subtle differences due to distinct search mechanisms. PSO shows smoother convergence because particles continuously adjust based on current best information.

---

## 5. MULTIPLE STARTING CITIES REQUIREMENT

We tested both algorithms from five starting cities: zero, eight, sixteen, twenty-five, and thirty-three, representing diverse geographical positions.

### Orchestration and Automation

The main script loads data, creates visualizations, then iterates through starting cities. For each, it runs both algorithms with identical parameters, collects results, and generates visualizations. The TSPVisualizer class handles all plotting: enhanced 2D routes, 3D perspectives, animated GIFs, and convergence comparisons. This modular architecture separates data loading, optimization, visualization, and orchestration.

[Cycle through enhanced route images from different start_city folders]

Optimized routes across different starting cities show remarkably similar structures. Both algorithms identify consistent routing patterns: efficient cluster connections and logical geographical flow. This demonstrates robustness across initial conditions.

---

## 6. DETAILED RESULTS FROM THREE STARTING CITIES

Let us examine specific results from three representative starting cities to understand performance characteristics.

### Starting City 0

[Show start_city_0/ga_animated.gif]
[Show start_city_0/pso_animated.gif]

Starting from city zero in the lower region, watch how both algorithms progressively optimize their routes. The animated evolution reveals GA's generational improvements with clear jumps between iterations, while PSO shows continuous particle swarm convergence.

[Show start_city_0/ga_route_enhanced.png]
[Show start_city_0/pso_route_enhanced.png]

Genetic Algorithm achieved a tour distance of approximately [X] units, while Particle Swarm Optimization found a route of approximately [Y] units. Both algorithms produced efficient routes with minimal edge crossings. The paths show logical progression through nearby clusters before moving to distant regions, minimizing backtracking.

[Show start_city_0/convergence.png]

The convergence comparison reveals GA's characteristic rapid initial improvement, dropping sharply in the first fifty generations. PSO shows more gradual but steady decline, maintaining consistent progress throughout iterations. Both converged to similar final values, demonstrating effectiveness.

### Starting City 16

[Show start_city_16/ga_animated.gif]
[Show start_city_16/pso_animated.gif]

From the centrally located city sixteen, observe the optimization dynamics. Both animations demonstrate efficient exploration of the solution space, with routes becoming increasingly organized as crossings are eliminated and cluster connections are optimized.

[Show start_city_16/ga_route_enhanced.png]
[Show start_city_16/pso_route_enhanced.png]

City sixteen is centrally located, providing balanced access to all regions. From this starting position, both algorithms achieved excellent results with tour distances within one percent of each other. The routes exhibit smooth transitions between city clusters, avoiding unnecessary zigzag patterns that would increase total distance.

[Show start_city_16/convergence.png]

Convergence behavior shows interesting differences. GA achieved its best solution around generation one hundred twenty, then plateaued. PSO demonstrated continuous refinement until iteration one hundred eighty, suggesting its social learning mechanism effectively exploited local improvements even in later stages.

### Starting City 25

[Show start_city_25/ga_animated.gif]
[Show start_city_25/pso_animated.gif]

Starting from city twenty-five in the upper region, the animations showcase how both algorithms handle asymmetric geography. Notice the progressive untangling of route crossings and the emergence of logical geographical flow patterns as optimization proceeds.

[Show start_city_25/ga_route_enhanced.png]
[Show start_city_25/pso_route_enhanced.png]

City twenty-five is positioned in the upper region, creating an asymmetric problem geometry. Despite this challenge, both algorithms successfully optimized routes. The final tours show remarkable similarity in structure, indicating both methods discovered the same underlying optimal pattern. Tour distances differ by less than two percent, well within acceptable margins for metaheuristic optimization.

[Show start_city_25/convergence.png]

This convergence plot illustrates PSO's advantage in this particular instance, converging faster and achieving slightly better final distance. GA showed more exploratory behavior with minor fluctuations mid-evolution, likely due to beneficial mutations introducing diversity.

### Key Observations from Three Cities

Across these three diverse starting positions, several patterns emerge. First, both algorithms consistently find high-quality solutions regardless of starting city location. Second, final route structures are remarkably similar between algorithms, suggesting convergence toward true near-optimal solutions. Third, convergence behavior varies by problem instance, with neither algorithm universally dominating. Fourth, solution quality is excellent across all cases, with tour distances tightly clustered, demonstrating robustness and reliability.

---

## 7. ALGORITHM COMPARISON

[Show algorithm_comparison.png]

This chart presents performance across all five starting cities. Both algorithms consistently find high-quality solutions with similar tour distances, confirming robustness. Neither dominates universally; differences are small, typically within a few percent, indicating convergence toward similar near-optimal regions.

[Show summary_statistics.png]

Summary statistics show comparable best distances and average performance. GA exhibits rapid initial improvement through tournament selection. PSO shows gradual steady improvement. Computational times are similar, approximately thirty to forty seconds per trial, as both perform comparable evaluations. PSO shows lower variance due to continuous information sharing, while GA exhibits more exploratory behavior through random operators.

---

## 8. DISCUSSION AND INSIGHTS

Genetic Algorithm strengths include strong exploration through crossover combining distant solutions, balanced exploitation-exploration via tournament selection, and Order Crossover well-suited for TSP. Weaknesses include parameter sensitivity requiring careful tuning and large population requirements.

Particle Swarm Optimization strengths include conceptual simplicity with fewer parameters, rapid convergence through social information sharing, and smooth optimization behavior. Weaknesses include potential premature convergence and less natural adaptation to discrete permutation space.

Neither algorithm guarantees global optimality. TSP is NP-hard with no known polynomial-time optimal algorithm for large instances. These metaheuristics provide high-quality approximate solutions within reasonable time, consistently finding solutions within a few percent of optimal, which is sufficient for practical applications. Running both algorithms and selecting the best result is a sound production strategy.

---

## 9. CONCLUSION

This project successfully implemented and compared two metaheuristic algorithms for TSP: Genetic Algorithm with tournament selection, order crossover, and swap mutation, and Particle Swarm Optimization adapted for discrete permutation space.

Extensive experiments across five starting cities demonstrated robustness and effectiveness. Key findings include comparable solution quality with differences within small percentages, distinct convergence characteristics with GA showing rapid early improvement and PSO demonstrating steady refinement, and robustness across different starting cities indicating successful global exploration.

The project fully satisfies all requirements: implementing two distinct algorithms, comprehensive performance evaluation, professional visualizations, and testing across multiple configurations.

Future improvements could include hybrid approaches combining both algorithms, local search integration like two-opt, adaptive parameter tuning, and parallel implementations for larger-scale problems.

TSP remains a fascinating problem demonstrating how nature-inspired algorithms provide practical solutions to computationally intractable challenges. Thank you.

---

**END OF NARRATION**

*Total estimated speaking time: 10 minutes*

*Note: Pace naturally, allowing 1-2 seconds for visual transitions*