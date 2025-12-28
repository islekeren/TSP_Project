from data_loader import TSPDataLoader
from genetic_algorithm import GeneticAlgorithmTSP
from particle_swarm import ParticleSwarmTSP
from visualizer import TSPVisualizer
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def main():
    """
    TSP Project - Genetic Algorithm & Particle Swarm Optimization
    with Impressive Visualizations
    """
    print("="*70)
    print("🚀 TSP PROJECT - EVOLUTIONARY ALGORITHMS")
    print("="*70)
    
    # Setup paths
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')
    results_dir = os.path.join(base_dir, 'results')
    
    city_file = os.path.join(data_dir, 'cityData.txt')
    distance_file = os.path.join(data_dir, 'intercityDistance.txt')

    # 1. LOAD DATA
    print("\n📂 Loading data...")
    loader = TSPDataLoader(city_file=city_file, distance_file=distance_file)
    cities = loader.load_cities()
    distance_matrix = loader.load_distances()
    
    # Initialize visualizer
    visualizer = TSPVisualizer(cities)
    
    # Create comprehensive visualizations directory
    os.makedirs(results_dir, exist_ok=True)
    
    # 2. CREATE INITIAL VISUALIZATIONS
    print("\n🎨 Creating initial visualizations...")
    print("   └ Cities overview map...")
    visualizer.plot_cities_map(save_path=os.path.join(results_dir, 'cities_overview.png'))
    
    print("   └ Distance matrix heatmap...")
    visualizer.create_distance_heatmap(distance_matrix, 
                                       save_path=os.path.join(results_dir, 'distance_heatmap.png'))
    
    # 3. SELECT START CITIES
    n_cities = len(cities)
    start_cities = [0, n_cities//5, 2*n_cities//5, 3*n_cities//5, 4*n_cities//5]
    print(f"\n📍 Analyzing {n_cities} cities with {len(start_cities)} starting points: {start_cities}")
    
    results = {}
    all_results = {}  # For comprehensive report
    
    # 4. RUN ALGORITHMS FOR EACH START CITY
    for idx, start_city in enumerate(start_cities, 1):
        print(f"\n{'='*70}")
        print(f"📍 SCENARIO {idx}/{len(start_cities)}: Start City = {start_city}")
        print(f"{'='*70}")
        
        # Create directory for this start city
        start_dir = os.path.join(results_dir, f'start_city_{start_city}')
        os.makedirs(start_dir, exist_ok=True)
        
        # A. GENETIC ALGORITHM
        print("\n🧬 Running Genetic Algorithm...")
        ga = GeneticAlgorithmTSP(
            distance_matrix=distance_matrix,
            population_size=100,
            generations=200,
            mutation_rate=0.02,
            crossover_rate=0.9,
            start_city=start_city
        )
        ga_route, ga_distance, ga_time = ga.solve()
        ga_history = ga.convergence_history
        
        # B. PARTICLE SWARM OPTIMIZATION
        print("\n🐝 Running Particle Swarm Optimization...")
        pso = ParticleSwarmTSP(
            distance_matrix=distance_matrix,
            n_particles=50,
            iterations=200,
            w=0.5,
            c1=1.5,
            c2=1.5,
            start_city=start_city
        )
        pso_route, pso_distance, pso_time = pso.solve()
        pso_history = pso.convergence_history
        
        # Store results
        results[start_city] = {'GA': ga_distance, 'PSO': pso_distance}
        all_results[start_city] = {
            'GA': {'distance': ga_distance, 'route': ga_route, 'time': ga_time},
            'PSO': {'distance': pso_distance, 'route': pso_route, 'time': pso_time}
        }
        
        # C. CREATE VISUALIZATIONS FOR THIS START CITY
        print("\n🎨 Creating visualizations...")
        
        # Enhanced route visualizations
        print("   └ GA enhanced route...")
        visualizer.plot_route_enhanced(
            ga_route, ga_distance, "Genetic Algorithm", start_city,
            save_path=os.path.join(start_dir, 'ga_route_enhanced.png'),
            distance_matrix=distance_matrix
        )
        
        print("   └ PSO enhanced route...")
        visualizer.plot_route_enhanced(
            pso_route, pso_distance, "Particle Swarm Optimization", start_city,
            save_path=os.path.join(start_dir, 'pso_route_enhanced.png'),
            distance_matrix=distance_matrix
        )
        
        # 3D visualizations
        print("   └ GA 3D route...")
        visualizer.plot_route_3d(
            ga_route, ga_distance, "Genetic Algorithm", start_city,
            save_path=os.path.join(start_dir, 'ga_route_3d.png')
        )
        
        print("   └ PSO 3D route...")
        visualizer.plot_route_3d(
            pso_route, pso_distance, "Particle Swarm Optimization", start_city,
            save_path=os.path.join(start_dir, 'pso_route_3d.png')
        )
        
        # Convergence comparison
        print("   └ Convergence comparison...")
        visualizer.plot_convergence(
            ga_history, pso_history, start_city,
            save_path=os.path.join(start_dir, 'convergence.png')
        )
        
        # Animated routes for both GA and PSO
        print("   └ Creating animated routes (this may take 1-2 minutes)...")
        visualizer.create_animated_route(
            ga_route, ga_distance, "Genetic Algorithm", start_city,
            save_path=os.path.join(start_dir, 'ga_animated.gif')
        )
        visualizer.create_animated_route(
            pso_route, pso_distance, "Particle Swarm Optimization", start_city,
            save_path=os.path.join(start_dir, 'pso_animated.gif')
        )
        
        # D. PRINT RESULTS
        winner = "GA" if ga_distance < pso_distance else "PSO"
        improvement = abs(ga_distance - pso_distance)
        print(f"\n📊 RESULTS:")
        print(f"   GA  → Distance: {ga_distance:.2f} km | Time: {ga_time:.2f}s")
        print(f"   PSO → Distance: {pso_distance:.2f} km | Time: {pso_time:.2f}s")
        print(f"   🏆 Winner: {winner} (by {improvement:.2f} km)")
    
    # 5. OVERALL COMPARISON & SUMMARY
    print(f"\n{'='*70}")
    print("📈 OVERALL ANALYSIS & COMPARISON")
    print(f"{'='*70}")
    
    print("\n🎨 Creating comprehensive comparison visualizations...")
    
    # Multi-start comparison
    print("   └ Multi-start comparison chart...")
    visualizer.plot_comparison_bar(
        results, save_path=os.path.join(results_dir, 'algorithm_comparison.png')
    )
    
    # Comprehensive report
    print("   └ Generating comprehensive report...")
    visualizer.create_comprehensive_report(
        all_results, distance_matrix, save_dir=results_dir
    )
    
    # Summary table
    print("\n📋 SUMMARY TABLE:")
    print(f"{'Start City':<12} {'GA Distance':<15} {'PSO Distance':<15} {'Winner':<10} {'Difference':<12}")
    print("-" * 70)
    
    ga_wins = 0
    pso_wins = 0
    total_ga_dist = 0
    total_pso_dist = 0
    
    for city in start_cities:
        ga_dist = results[city]['GA']
        pso_dist = results[city]['PSO']
        winner = "GA" if ga_dist < pso_dist else "PSO"
        diff = abs(ga_dist - pso_dist)
        
        if winner == "GA":
            ga_wins += 1
        else:
            pso_wins += 1
            
        total_ga_dist += ga_dist
        total_pso_dist += pso_dist
        
        print(f"{city:<12} {ga_dist:<15.2f} {pso_dist:<15.2f} {winner:<10} {diff:<12.2f}")
    
    # Overall statistics
    print("\n" + "="*70)
    print("📊 FINAL STATISTICS")
    print("="*70)
    print(f"GA  → Wins: {ga_wins}/{len(start_cities)} | Avg Distance: {total_ga_dist/len(start_cities):.2f} km")
    print(f"PSO → Wins: {pso_wins}/{len(start_cities)} | Avg Distance: {total_pso_dist/len(start_cities):.2f} km")
    
    overall_winner = "Genetic Algorithm" if ga_wins > pso_wins else "Particle Swarm Optimization"
    print(f"\n🏆 Overall Winner: {overall_winner}")
    
    print(f"\n{'='*70}")
    print("✅ ANALYSIS COMPLETE!")
    print(f"{'='*70}")
    print(f"\n📁 All results saved to: {results_dir}")
    print("\nGenerated visualizations:")
    print("  • cities_overview.png          - Comprehensive city map")
    print("  • distance_heatmap.png         - Distance matrix heatmap")
    print("  • algorithm_comparison.png     - Multi-start comparison")
    print("  • summary_statistics.png       - Performance dashboard")
    print(f"\n  For each start city ({len(start_cities)} cities):")
    print("    • ga_route_enhanced.png      - GA solution with statistics")
    print("    • pso_route_enhanced.png     - PSO solution with statistics")
    print("    • ga_route_3d.png           - GA 3D visualization")
    print("    • pso_route_3d.png          - PSO 3D visualization")
    print("    • convergence.png           - Algorithm convergence")
    print("    • ga_animated.gif (first)   - GA animation")
    print("    • pso_animated.gif (first)  - PSO animation")
    
    print(f"\n{'='*70}\n")


if __name__ == "__main__":
    main()
