import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as mpatches
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns

class TSPVisualizer:
    """
    Advanced Visualizer for TSP results with impressive visualization features
    """
    
    def __init__(self, cities_df):
        """
        Args:
            cities_df: DataFrame containing city information
        """
        self.cities = cities_df
        # Set style for better aesthetics
        plt.style.use('seaborn-v0_8-darkgrid')
        sns.set_palette("husl")
    
    def plot_cities_map(self, save_path=None):
        """
        Create an impressive standalone visualization of all cities
        with various visual enhancements
        """
        fig = plt.figure(figsize=(16, 10))
        
        # Main plot with cities
        ax1 = plt.subplot(2, 2, (1, 3))
        
        x_coords = self.cities['X_Coordinate'].values
        y_coords = self.cities['Y_Coordinate'].values
        
        # Create gradient colors based on city position
        colors = np.sqrt((x_coords - x_coords.mean())**2 + 
                        (y_coords - y_coords.mean())**2)
        
        # Scatter plot with gradient colors
        scatter = ax1.scatter(x_coords, y_coords, 
                            c=colors, s=300, cmap='plasma',
                            alpha=0.7, edgecolors='black', 
                            linewidth=2, zorder=3)
        
        # Add city labels with styling
        for idx, row in self.cities.iterrows():
            ax1.annotate(str(row['CityID']), 
                       (row['X_Coordinate'], row['Y_Coordinate']),
                       fontsize=10, ha='center', va='center', 
                       fontweight='bold', color='white',
                       bbox=dict(boxstyle='circle,pad=0.3', 
                               facecolor='black', alpha=0.6))
        
        # Add colorbar
        cbar = plt.colorbar(scatter, ax=ax1)
        cbar.set_label('Distance from Center', fontsize=10, fontweight='bold')
        
        # Title and labels
        ax1.set_title('TSP Cities Map - Complete Overview\n42 Cities', 
                     fontsize=16, fontweight='bold', pad=20)
        ax1.set_xlabel('X Coordinate', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Y Coordinate', fontsize=12, fontweight='bold')
        ax1.grid(True, alpha=0.3, linestyle='--')
        
        # Add statistics box
        stats_text = (
            f'Number of Cities: {len(self.cities)}\n'
            f'X Range: [{x_coords.min():.1f}, {x_coords.max():.1f}]\n'
            f'Y Range: [{y_coords.min():.1f}, {y_coords.max():.1f}]\n'
            f'Center: ({x_coords.mean():.1f}, {y_coords.mean():.1f})'
        )
        ax1.text(0.02, 0.98, stats_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        # Density heatmap
        ax2 = plt.subplot(2, 2, 2)
        heatmap, xedges, yedges = np.histogram2d(x_coords, y_coords, bins=15)
        extent = [xedges[0], xedges[-1], yedges[0], yedges[-1]]
        im = ax2.imshow(heatmap.T, extent=extent, origin='lower', 
                       cmap='YlOrRd', alpha=0.8, aspect='auto')
        ax2.set_title('City Density Heatmap', fontsize=12, fontweight='bold')
        ax2.set_xlabel('X Coordinate', fontsize=10)
        ax2.set_ylabel('Y Coordinate', fontsize=10)
        plt.colorbar(im, ax=ax2, label='Density')
        
        # Distribution plots
        ax3 = plt.subplot(2, 2, 4)
        ax3.hist(x_coords, bins=20, alpha=0.5, label='X Coordinates', 
                color='blue', edgecolor='black')
        ax3.hist(y_coords, bins=20, alpha=0.5, label='Y Coordinates', 
                color='red', edgecolor='black')
        ax3.set_title('Coordinate Distribution', fontsize=12, fontweight='bold')
        ax3.set_xlabel('Coordinate Value', fontsize=10)
        ax3.set_ylabel('Frequency', fontsize=10)
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Cities map saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_route_3d(self, route, distance, algorithm_name, 
                      start_city, save_path=None):
        """
        Create a 3D visualization of the route with elevation based on distance
        """
        from mpl_toolkits.mplot3d import Axes3D
        
        fig = plt.figure(figsize=(14, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        x_coords = self.cities['X_Coordinate'].values
        y_coords = self.cities['Y_Coordinate'].values
        
        # Create Z coordinates based on cumulative distance
        z_coords = np.zeros(len(self.cities))
        cumulative_dist = 0
        for i in range(len(route) - 1):
            city1 = route[i]
            city2 = route[i + 1]
            dist = np.sqrt((x_coords[city2] - x_coords[city1])**2 + 
                          (y_coords[city2] - y_coords[city1])**2)
            cumulative_dist += dist
            z_coords[city2] = cumulative_dist
        
        # Plot cities
        scatter = ax.scatter(x_coords, y_coords, z_coords, 
                           c=z_coords, s=100, cmap='viridis',
                           alpha=0.8, edgecolors='black', linewidth=1)
        
        # Draw the route in 3D
        for i in range(len(route) - 1):
            city1 = route[i]
            city2 = route[i + 1]
            ax.plot([x_coords[city1], x_coords[city2]], 
                   [y_coords[city1], y_coords[city2]],
                   [z_coords[city1], z_coords[city2]],
                   'r-', linewidth=2, alpha=0.7)
        
        # Return to start
        ax.plot([x_coords[route[-1]], x_coords[route[0]]], 
               [y_coords[route[-1]], y_coords[route[0]]],
               [z_coords[route[-1]], z_coords[route[0]]],
               'r-', linewidth=2, alpha=0.7)
        
        # Mark start city
        ax.scatter(x_coords[start_city], y_coords[start_city], z_coords[start_city],
                  c='green', s=500, marker='*', edgecolors='darkgreen', linewidth=2)
        
        ax.set_title(f'{algorithm_name} - 3D Route Visualization\n'
                    f'Distance: {distance:.2f} km',
                    fontsize=14, fontweight='bold')
        ax.set_xlabel('X Coordinate', fontsize=10, fontweight='bold')
        ax.set_ylabel('Y Coordinate', fontsize=10, fontweight='bold')
        ax.set_zlabel('Cumulative Distance', fontsize=10, fontweight='bold')
        
        plt.colorbar(scatter, ax=ax, label='Cumulative Distance', shrink=0.5)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ 3D route saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_route_enhanced(self, route, distance, algorithm_name, 
                           start_city, save_path=None, distance_matrix=None):
        """
        Enhanced 2D route visualization with multiple visual features
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
        
        x_coords = self.cities['X_Coordinate'].values
        y_coords = self.cities['Y_Coordinate'].values
        
        # ===== LEFT PANEL: Route Visualization =====
        # Plot all cities with gradient
        colors = plt.cm.viridis(np.linspace(0, 1, len(route)))
        
        # Draw the route with gradient colors
        for i in range(len(route)):
            city_idx = route[i]
            ax1.scatter(x_coords[city_idx], y_coords[city_idx], 
                       c=[colors[i]], s=200, zorder=3,
                       edgecolors='black', linewidth=1.5)
            
            # Add labels
            ax1.annotate(f'{city_idx}\n({i})', 
                       (x_coords[city_idx], y_coords[city_idx]),
                       fontsize=8, ha='center', va='center', 
                       fontweight='bold', color='white')
        
        # Draw route segments with varying thickness
        for i in range(len(route)):
            city1 = route[i]
            city2 = route[(i + 1) % len(route)]
            
            x1, y1 = x_coords[city1], y_coords[city1]
            x2, y2 = x_coords[city2], y_coords[city2]
            
            # Line thickness decreases along the route
            alpha = 0.8 - (i / len(route)) * 0.3
            linewidth = 3 - (i / len(route)) * 1
            
            ax1.plot([x1, x2], [y1, y2], 'r-', 
                    linewidth=linewidth, alpha=alpha, zorder=2)
            
            # Add arrows
            dx, dy = x2 - x1, y2 - y1
            if abs(dx) > 0.1 or abs(dy) > 0.1:
                ax1.arrow(x1 + dx*0.3, y1 + dy*0.3, dx*0.4, dy*0.4,
                        head_width=2, head_length=2, 
                        fc='darkred', ec='darkred', alpha=0.6, zorder=2)
        
        # Highlight start city
        ax1.scatter(x_coords[start_city], y_coords[start_city], 
                   c='lime', s=500, marker='*', zorder=5,
                   edgecolors='darkgreen', linewidth=3,
                   label='Start/End City')
        
        ax1.set_title(f'{algorithm_name} - Optimal Route\n'
                     f'Start City: {start_city} | Distance: {distance:.2f} km',
                     fontsize=13, fontweight='bold')
        ax1.set_xlabel('X Coordinate', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Y Coordinate', fontsize=11, fontweight='bold')
        ax1.legend(loc='upper right', fontsize=10)
        ax1.grid(True, alpha=0.3, linestyle='--')
        
        # ===== RIGHT PANEL: Route Statistics =====
        # Calculate segment distances
        segment_distances = []
        for i in range(len(route)):
            city1 = route[i]
            city2 = route[(i + 1) % len(route)]
            if distance_matrix is not None:
                seg_dist = distance_matrix[city1, city2]
            else:
                seg_dist = np.sqrt((x_coords[city2] - x_coords[city1])**2 + 
                                  (y_coords[city2] - y_coords[city1])**2)
            segment_distances.append(seg_dist)
        
        # Plot segment distances
        segments = np.arange(len(segment_distances))
        bars = ax2.bar(segments, segment_distances, color=colors, 
                      alpha=0.7, edgecolor='black', linewidth=1)
        
        # Highlight longest and shortest segments
        max_idx = np.argmax(segment_distances)
        min_idx = np.argmin(segment_distances)
        bars[max_idx].set_color('red')
        bars[min_idx].set_color('green')
        
        ax2.set_title('Segment Distance Analysis', fontsize=13, fontweight='bold')
        ax2.set_xlabel('Segment Number', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Distance (km)', fontsize=11, fontweight='bold')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # Add statistics text
        stats_text = (
            f'Total Distance: {distance:.2f} km\n'
            f'Avg Segment: {np.mean(segment_distances):.2f} km\n'
            f'Max Segment: {np.max(segment_distances):.2f} km\n'
            f'Min Segment: {np.min(segment_distances):.2f} km\n'
            f'Std Dev: {np.std(segment_distances):.2f} km'
        )
        ax2.text(0.98, 0.97, stats_text, transform=ax2.transAxes,
                fontsize=10, verticalalignment='top', horizontalalignment='right',
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Enhanced route saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_route(self, route, distance, algorithm_name, 
                   start_city, save_path=None):
        """
        Plot the route on a 2D graph (standard version for backward compatibility)
        """
        fig, ax = plt.subplots(figsize=(12, 9))
        
        # City coordinates
        x_coords = self.cities['X_Coordinate'].values
        y_coords = self.cities['Y_Coordinate'].values
        
        # Plot all cities with better styling
        ax.scatter(x_coords, y_coords, c='skyblue', 
                  s=250, zorder=3, edgecolors='navy', linewidth=2,
                  alpha=0.8)
        
        # Label city IDs with better visibility
        for idx, row in self.cities.iterrows():
            ax.annotate(str(row['CityID']), 
                       (row['X_Coordinate'], row['Y_Coordinate']),
                       fontsize=9, ha='center', va='center', 
                       fontweight='bold', color='white',
                       bbox=dict(boxstyle='circle,pad=0.3', 
                               facecolor='darkblue', alpha=0.7))
        
        # Draw the route with gradient effect
        for i in range(len(route) - 1):
            city1 = route[i]
            city2 = route[i + 1]
            
            x1, y1 = x_coords[city1], y_coords[city1]
            x2, y2 = x_coords[city2], y_coords[city2]
            
            # Gradient color effect
            alpha = 0.9 - (i / len(route)) * 0.3
            ax.plot([x1, x2], [y1, y2], 'r-', linewidth=2.5, alpha=alpha, zorder=2)
            
            # Add arrow to show direction
            dx = x2 - x1
            dy = y2 - y1
            if abs(dx) > 0.1 or abs(dy) > 0.1:
                ax.arrow(x1, y1, dx*0.8, dy*0.8, 
                        head_width=2, head_length=2, 
                        fc='darkred', ec='darkred', alpha=0.7)
        
        # Return from last city to the start
        x1, y1 = x_coords[route[-1]], y_coords[route[-1]]
        x2, y2 = x_coords[route[0]], y_coords[route[0]]
        ax.plot([x1, x2], [y1, y2], 'r--', linewidth=2.5, alpha=0.7, 
               label='Return to Start')
        
        # Mark the start city (large green star)
        ax.scatter(x_coords[start_city], y_coords[start_city], 
                  c='lime', s=600, marker='*', 
                  zorder=5, edgecolors='darkgreen', linewidth=3,
                  label='Start/End City')
        
        # Title and labels with enhanced styling
        ax.set_title(f'{algorithm_name} - TSP Solution\n'
                    f'Start City: {start_city} | '
                    f'Total Distance: {distance:.2f} km',
                    fontsize=14, fontweight='bold', pad=15)
        ax.set_xlabel('X Coordinate', fontsize=11, fontweight='bold')
        ax.set_ylabel('Y Coordinate', fontsize=11, fontweight='bold')
        ax.legend(fontsize=10, loc='best')
        ax.grid(True, alpha=0.4, linestyle='--')
        
        # Add background color
        ax.set_facecolor('#f0f0f0')
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Figure saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_convergence(self, ga_history, pso_history, 
                        start_city, save_path=None):
        """
        Enhanced convergence curves visualization for both algorithms
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # Left panel: Convergence curves
        ax1.plot(ga_history, label='Genetic Algorithm', 
               linewidth=3, color='#2E86AB', marker='o', 
               markersize=4, markevery=max(1, len(ga_history)//20))
        ax1.plot(pso_history, label='Particle Swarm Optimization', 
               linewidth=3, color='#A23B72', marker='s',
               markersize=4, markevery=max(1, len(pso_history)//20))
        
        ax1.set_title(f'Algorithm Convergence Comparison\nStart City: {start_city}',
                    fontsize=14, fontweight='bold')
        ax1.set_xlabel('Iteration/Generation', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Best Distance (km)', fontsize=11, fontweight='bold')
        ax1.legend(fontsize=11, loc='upper right')
        ax1.grid(True, alpha=0.4, linestyle='--')
        ax1.set_facecolor('#f8f9fa')
        
        # Add improvement percentage
        ga_improvement = ((ga_history[0] - ga_history[-1]) / ga_history[0]) * 100
        pso_improvement = ((pso_history[0] - pso_history[-1]) / pso_history[0]) * 100
        
        improvement_text = (
            f'GA Improvement: {ga_improvement:.2f}%\n'
            f'PSO Improvement: {pso_improvement:.2f}%'
        )
        ax1.text(0.02, 0.02, improvement_text, transform=ax1.transAxes,
                fontsize=10, verticalalignment='bottom',
                bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
        
        # Right panel: Detailed comparison
        iterations = np.arange(len(ga_history))
        ax2.fill_between(iterations, ga_history, alpha=0.3, 
                        color='#2E86AB', label='GA Range')
        ax2.fill_between(iterations, pso_history, alpha=0.3, 
                        color='#A23B72', label='PSO Range')
        ax2.plot(ga_history, linewidth=2, color='#2E86AB', label='GA Best')
        ax2.plot(pso_history, linewidth=2, color='#A23B72', label='PSO Best')
        
        # Highlight final values
        ax2.scatter([len(ga_history)-1], [ga_history[-1]], 
                   s=200, c='#2E86AB', marker='D', 
                   edgecolors='black', linewidth=2, zorder=5)
        ax2.scatter([len(pso_history)-1], [pso_history[-1]], 
                   s=200, c='#A23B72', marker='D',
                   edgecolors='black', linewidth=2, zorder=5)
        
        ax2.set_title('Convergence with Filled Areas', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Iteration/Generation', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Best Distance (km)', fontsize=11, fontweight='bold')
        ax2.legend(fontsize=10, loc='upper right')
        ax2.grid(True, alpha=0.4, linestyle='--')
        ax2.set_facecolor('#f8f9fa')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Convergence plot saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_comparison_bar(self, results_dict, save_path=None):
        """
        Enhanced bar chart comparison for different start cities
        """
        start_cities = list(results_dict.keys())
        ga_distances = [results_dict[sc]['GA'] for sc in start_cities]
        pso_distances = [results_dict[sc]['PSO'] for sc in start_cities]
        
        x = np.arange(len(start_cities))
        width = 0.35
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        # ===== LEFT: Bar Chart =====
        bars1 = ax1.bar(x - width/2, ga_distances, width, 
                       label='Genetic Algorithm', color='#3498db', 
                       alpha=0.8, edgecolor='black', linewidth=1.5)
        bars2 = ax1.bar(x + width/2, pso_distances, width, 
                       label='PSO', color='#e74c3c', 
                       alpha=0.8, edgecolor='black', linewidth=1.5)
        
        ax1.set_title('Algorithm Comparison by Start City',
                     fontsize=14, fontweight='bold')
        ax1.set_xlabel('Start City', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Total Distance (km)', fontsize=11, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels([str(c) for c in start_cities], fontsize=10)
        ax1.legend(fontsize=11, loc='upper right')
        ax1.grid(True, alpha=0.4, axis='y', linestyle='--')
        ax1.set_facecolor('#f8f9fa')
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.1f}',
                        ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        # ===== RIGHT: Win/Loss Analysis =====
        wins = {'GA': 0, 'PSO': 0, 'Tie': 0}
        for i in range(len(start_cities)):
            if ga_distances[i] < pso_distances[i]:
                wins['GA'] += 1
            elif pso_distances[i] < ga_distances[i]:
                wins['PSO'] += 1
            else:
                wins['Tie'] += 1
        
        # Pie chart
        colors_pie = ['#3498db', '#e74c3c', '#95a5a6']
        explode = (0.1, 0.1, 0)
        wedges, texts, autotexts = ax2.pie(wins.values(), labels=wins.keys(), 
                                           autopct='%1.1f%%', startangle=90,
                                           colors=colors_pie, explode=explode,
                                           shadow=True, textprops={'fontsize': 12, 'fontweight': 'bold'})
        
        ax2.set_title('Winner Distribution\n(Best Distance)', 
                     fontsize=14, fontweight='bold')
        
        # Add statistics box
        avg_ga = np.mean(ga_distances)
        avg_pso = np.mean(pso_distances)
        min_ga = np.min(ga_distances)
        min_pso = np.min(pso_distances)
        
        stats_text = (
            f'Average Distances:\n'
            f'  GA: {avg_ga:.2f} km\n'
            f'  PSO: {avg_pso:.2f} km\n\n'
            f'Best Solutions:\n'
            f'  GA: {min_ga:.2f} km\n'
            f'  PSO: {min_pso:.2f} km'
        )
        
        fig.text(0.98, 0.02, stats_text, fontsize=10,
                verticalalignment='bottom', horizontalalignment='right',
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Comparison chart saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_distance_heatmap(self, distance_matrix, save_path=None):
        """
        Create a heatmap visualization of the distance matrix
        """
        fig, ax = plt.subplots(figsize=(14, 12))
        
        # Create heatmap with custom colormap
        im = ax.imshow(distance_matrix, cmap='RdYlGn_r', aspect='auto')
        
        # Add colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Distance (km)', fontsize=12, fontweight='bold')
        
        # Set ticks
        n_cities = len(distance_matrix)
        tick_interval = max(1, n_cities // 10)
        ax.set_xticks(np.arange(0, n_cities, tick_interval))
        ax.set_yticks(np.arange(0, n_cities, tick_interval))
        ax.set_xticklabels(np.arange(0, n_cities, tick_interval))
        ax.set_yticklabels(np.arange(0, n_cities, tick_interval))
        
        # Labels and title
        ax.set_title('Intercity Distance Matrix Heatmap\n'
                    f'{n_cities} Cities',
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xlabel('City ID', fontsize=12, fontweight='bold')
        ax.set_ylabel('City ID', fontsize=12, fontweight='bold')
        
        # Add grid
        ax.set_xticks(np.arange(n_cities) - 0.5, minor=True)
        ax.set_yticks(np.arange(n_cities) - 0.5, minor=True)
        ax.grid(which='minor', color='gray', linestyle='-', linewidth=0.5, alpha=0.2)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Distance heatmap saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_animated_route(self, route, distance, algorithm_name, 
                             start_city, save_path=None):
        """
        Create an animated GIF showing the route construction step by step
        """
        x_coords = self.cities['X_Coordinate'].values
        y_coords = self.cities['Y_Coordinate'].values
        
        fig, ax = plt.subplots(figsize=(12, 9))
        
        def animate(frame):
            ax.clear()
            
            # Plot all cities
            ax.scatter(x_coords, y_coords, c='lightgray', 
                      s=200, zorder=2, edgecolors='black', linewidth=1.5, alpha=0.5)
            
            # Plot visited cities up to current frame
            for i in range(min(frame + 1, len(route))):
                city_idx = route[i]
                color = plt.cm.viridis(i / len(route))
                ax.scatter(x_coords[city_idx], y_coords[city_idx], 
                         c=[color], s=250, zorder=3,
                         edgecolors='black', linewidth=2)
                
                # Label
                ax.annotate(f'{city_idx}', 
                          (x_coords[city_idx], y_coords[city_idx]),
                          fontsize=10, ha='center', va='center', 
                          fontweight='bold', color='white')
            
            # Draw route segments up to current frame
            for i in range(min(frame, len(route) - 1)):
                city1 = route[i]
                city2 = route[i + 1]
                ax.plot([x_coords[city1], x_coords[city2]], 
                       [y_coords[city1], y_coords[city2]],
                       'r-', linewidth=3, alpha=0.7, zorder=2)
            
            # If animation complete, show return to start
            if frame >= len(route) - 1:
                ax.plot([x_coords[route[-1]], x_coords[route[0]]], 
                       [y_coords[route[-1]], y_coords[route[0]]],
                       'r--', linewidth=3, alpha=0.7, zorder=2)
            
            # Highlight start city
            ax.scatter(x_coords[start_city], y_coords[start_city], 
                      c='lime', s=600, marker='*', zorder=5,
                      edgecolors='darkgreen', linewidth=3)
            
            # Title with progress
            progress = min(100, (frame / len(route)) * 100)
            ax.set_title(f'{algorithm_name} - Route Construction\n'
                        f'Progress: {progress:.1f}% | Distance: {distance:.2f} km',
                        fontsize=13, fontweight='bold')
            ax.set_xlabel('X Coordinate', fontsize=11, fontweight='bold')
            ax.set_ylabel('Y Coordinate', fontsize=11, fontweight='bold')
            ax.grid(True, alpha=0.3, linestyle='--')
            ax.set_facecolor('#f0f0f0')
        
        # Create animation
        anim = FuncAnimation(fig, animate, frames=len(route) + 5, 
                           interval=200, repeat=True)
        
        if save_path:
            writer = PillowWriter(fps=5)
            anim.save(save_path, writer=writer)
            print(f"✓ Animated route saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_comprehensive_report(self, all_results, distance_matrix, 
                                   save_dir=None):
        """
        Create a comprehensive multi-page visualization report
        """
        if save_dir is None:
            save_dir = '../results'
        
        print("\n🎨 Creating comprehensive visualization report...")
        
        # 1. Cities overview map
        print("  └ Generating cities map...")
        self.plot_cities_map(save_path=f'{save_dir}/cities_overview.png')
        
        # 2. Distance matrix heatmap
        print("  └ Generating distance heatmap...")
        self.create_distance_heatmap(distance_matrix, 
                                     save_path=f'{save_dir}/distance_heatmap.png')
        
        # 3. Summary statistics visualization
        print("  └ Generating summary statistics...")
        self._plot_summary_statistics(all_results, 
                                      save_path=f'{save_dir}/summary_statistics.png')
        
        print("✓ Comprehensive report generated!")
    
    def _plot_summary_statistics(self, all_results, save_path=None):
        """
        Internal method to create summary statistics visualization
        """
        fig = plt.figure(figsize=(16, 10))
        
        # Extract data
        start_cities = sorted(all_results.keys())
        ga_distances = [all_results[sc]['GA']['distance'] for sc in start_cities]
        pso_distances = [all_results[sc]['PSO']['distance'] for sc in start_cities]
        
        # 1. Distance comparison
        ax1 = plt.subplot(2, 2, 1)
        x = np.arange(len(start_cities))
        width = 0.35
        ax1.bar(x - width/2, ga_distances, width, label='GA', 
               color='#3498db', alpha=0.8, edgecolor='black')
        ax1.bar(x + width/2, pso_distances, width, label='PSO', 
               color='#e74c3c', alpha=0.8, edgecolor='black')
        ax1.set_xlabel('Start City', fontweight='bold')
        ax1.set_ylabel('Distance (km)', fontweight='bold')
        ax1.set_title('Distance by Start City', fontsize=12, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels([str(c) for c in start_cities])
        ax1.legend()
        ax1.grid(True, alpha=0.3, axis='y')
        
        # 2. Box plot
        ax2 = plt.subplot(2, 2, 2)
        data_to_plot = [ga_distances, pso_distances]
        bp = ax2.boxplot(data_to_plot, labels=['GA', 'PSO'], patch_artist=True,
                         boxprops=dict(facecolor='lightblue', alpha=0.7),
                         medianprops=dict(color='red', linewidth=2))
        ax2.set_ylabel('Distance (km)', fontweight='bold')
        ax2.set_title('Distance Distribution', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3, axis='y')
        
        # 3. Performance metrics table
        ax3 = plt.subplot(2, 2, 3)
        ax3.axis('off')
        
        metrics = [
            ['Metric', 'GA', 'PSO'],
            ['Mean Distance', f'{np.mean(ga_distances):.2f}', f'{np.mean(pso_distances):.2f}'],
            ['Min Distance', f'{np.min(ga_distances):.2f}', f'{np.min(pso_distances):.2f}'],
            ['Max Distance', f'{np.max(ga_distances):.2f}', f'{np.max(pso_distances):.2f}'],
            ['Std Dev', f'{np.std(ga_distances):.2f}', f'{np.std(pso_distances):.2f}'],
        ]
        
        table = ax3.table(cellText=metrics, cellLoc='center', loc='center',
                         colWidths=[0.4, 0.3, 0.3])
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1, 2)
        
        # Style header row
        for i in range(3):
            table[(0, i)].set_facecolor('#3498db')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        ax3.set_title('Performance Metrics', fontsize=12, fontweight='bold', pad=20)
        
        # 4. Scatter plot comparison
        ax4 = plt.subplot(2, 2, 4)
        ax4.scatter(ga_distances, pso_distances, s=200, alpha=0.6, 
                   c=range(len(ga_distances)), cmap='viridis',
                   edgecolors='black', linewidth=2)
        
        # Add diagonal line
        min_val = min(min(ga_distances), min(pso_distances))
        max_val = max(max(ga_distances), max(pso_distances))
        ax4.plot([min_val, max_val], [min_val, max_val], 
                'r--', linewidth=2, label='Equal Performance')
        
        ax4.set_xlabel('GA Distance (km)', fontweight='bold')
        ax4.set_ylabel('PSO Distance (km)', fontweight='bold')
        ax4.set_title('GA vs PSO Scatter', fontsize=12, fontweight='bold')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        # Add labels for each point
        for i, sc in enumerate(start_cities):
            ax4.annotate(f'{sc}', (ga_distances[i], pso_distances[i]),
                        fontsize=8, ha='center')
        
        plt.suptitle('TSP Performance Summary - All Experiments', 
                    fontsize=16, fontweight='bold', y=0.995)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"✓ Summary statistics saved: {save_path}")
        else:
            plt.show()
        
        plt.close()
