# 🚀 TSP Solver - Genetic Algorithm & Particle Swarm Optimization

A comprehensive Traveling Salesman Problem (TSP) solver comparing Genetic Algorithm (GA) and Particle Swarm Optimization (PSO) with impressive visualizations.

## 📋 Overview

This project solves the Traveling Salesman Problem using two evolutionary algorithms:
- **Genetic Algorithm (GA)** - Evolution-based optimization using selection, crossover, and mutation
- **Particle Swarm Optimization (PSO)** - Swarm intelligence inspired by bird flocking behavior

The solution includes **professional visualizations** with 2D routes, 3D perspectives, animated GIFs, convergence analysis, and comprehensive performance dashboards.

## 🎯 Features

### Algorithms
- ✅ Genetic Algorithm with tournament selection and order crossover
- ✅ Particle Swarm Optimization with adaptive parameters
- ✅ Multiple starting city scenarios for robust comparison
- ✅ Convergence tracking and analysis

### Visualizations
- 🗺️ **Cities Overview** - Multi-panel map with density heatmap
- 🔥 **Distance Heatmap** - Color-coded distance matrix
- 📊 **Enhanced Route Plots** - 2D routes with segment analysis
- 🎢 **3D Visualizations** - Routes with cumulative distance
- 🎬 **Animated GIFs** - Step-by-step route construction
- 📈 **Convergence Curves** - Algorithm performance over time
- 🏆 **Comparison Charts** - Multi-algorithm performance analysis
- 📋 **Performance Dashboard** - Comprehensive statistics

## 📦 Installation

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### Setup

1. **Clone or download the project**

2. **Create and activate virtual environment**
```bash
cd TSP_Project
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Run the Complete Analysis

```bash
cd src
python main.py
```

This will:
1. Load city data (42 cities)
2. Create initial visualizations (city map, distance heatmap)
3. Run both algorithms on 5 different starting cities
4. Generate comprehensive visualizations for each scenario
5. Create comparison charts and performance dashboard
6. Display summary statistics

### Expected Runtime
- **Full analysis**: ~2-3 minutes
- **Per start city**: ~30-40 seconds
- **Visualizations**: Additional ~20-30 seconds per start city

## 📊 Results Structure

After running, results are organized in the `results/` directory:

```
results/
├── cities_overview.png          # City layout with statistics
├── distance_heatmap.png         # Distance matrix visualization
├── algorithm_comparison.png     # Multi-start comparison
├── summary_statistics.png       # Performance dashboard
│
├── start_city_0/               # Results for starting city 0
│   ├── ga_route_enhanced.png   # GA solution with analysis
│   ├── pso_route_enhanced.png  # PSO solution with analysis
│   ├── ga_route_3d.png        # 3D visualization
│   ├── pso_route_3d.png       # 3D visualization
│   ├── convergence.png        # Convergence comparison
│   ├── ga_animated.gif        # Animated GA solution
│   └── pso_animated.gif       # Animated PSO solution
│
├── start_city_8/               # Results for starting city 8
├── start_city_16/              # Results for starting city 16
├── start_city_25/              # Results for starting city 25
└── start_city_33/              # Results for starting city 33
```

## 🎨 Visualization Examples

### Cities Overview
Multi-panel visualization showing:
- City positions with gradient coloring
- Density heatmap
- Coordinate distributions
- Statistical summary

### Enhanced Route Plots
Dual-panel display featuring:
- Route visualization with gradient colors
- Segment distance bar chart
- Statistical analysis (min, max, avg, std dev)
- Sequential city numbering

### 3D Visualizations
Three-dimensional route representation with:
- Cumulative distance as Z-axis
- Color-coded progress
- Rotating perspective

### Convergence Analysis
Algorithm comparison showing:
- Optimization progress over iterations
- Improvement percentages
- Final solution markers
- Filled area plots

## ⚙️ Configuration

### Algorithm Parameters

You can modify algorithm parameters in `main.py`:

**Genetic Algorithm:**
```python
ga = GeneticAlgorithmTSP(
    distance_matrix=distance_matrix,
    population_size=100,      # Population size
    generations=200,          # Number of generations
    mutation_rate=0.02,       # Mutation probability
    crossover_rate=0.9,       # Crossover probability
    start_city=start_city
)
```

**Particle Swarm Optimization:**
```python
pso = ParticleSwarmTSP(
    distance_matrix=distance_matrix,
    n_particles=50,           # Number of particles
    iterations=200,           # Number of iterations
    w=0.5,                    # Inertia weight
    c1=1.5,                   # Cognitive parameter
    c2=1.5,                   # Social parameter
    start_city=start_city
)
```

### Starting Cities

Modify the number of starting cities in `main.py`:
```python
# Current: 5 evenly distributed cities
start_cities = [0, n_cities//5, 2*n_cities//5, 3*n_cities//5, 4*n_cities//5]

# Custom example: Test specific cities
start_cities = [0, 10, 20, 30]
```

## 📈 Performance Analysis

The project provides comprehensive performance metrics:

### Quantitative Metrics
- Best distance found (km)
- Execution time (seconds)
- Win/loss ratio between algorithms
- Average distances across scenarios
- Standard deviation

### Visual Metrics
- Convergence speed
- Solution quality
- Segment distribution
- Algorithm consistency

## 🏗️ Project Structure

```
TSP_Project/
├── data/
│   ├── cityData.txt           # City coordinates (42 cities)
│   └── intercityDistance.txt  # Distance matrix
│
├── src/
│   ├── main.py               # Main program (run this!)
│   ├── data_loader.py        # Data loading utilities
│   ├── genetic_algorithm.py  # GA implementation
│   ├── particle_swarm.py     # PSO implementation
│   ├── visualizer.py         # Visualization module
│   └── utils.py              # Helper functions
│
├── results/                  # Generated visualizations
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## 🔧 Troubleshooting

### Common Issues

**Issue: Module not found errors**
```bash
# Make sure you're in the virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

**Issue: Visualization windows not displaying**
- All visualizations are automatically saved to files
- Check the `results/` directory for generated images

**Issue: Out of memory errors**
- Reduce `population_size` or `n_particles`
- Reduce number of `generations` or `iterations`
- Disable animation generation in main.py (remove animation code for all start cities)

**Issue: Slow performance**
- Reduce the number of start cities
- Decrease generations/iterations
- Comment out 3D visualizations or animations

## 📚 Algorithm Details

### Genetic Algorithm
1. **Initialization**: Random population of routes
2. **Selection**: Tournament selection (best of 5)
3. **Crossover**: Order crossover (OX) maintaining route validity
4. **Mutation**: Swap mutation preserving start city
5. **Evolution**: Iterative improvement over generations

### Particle Swarm Optimization
1. **Initialization**: Random particle positions (routes)
2. **Velocity**: Swap sequences between routes
3. **Update**: Personal best and global best tracking
4. **Movement**: Particles move toward best solutions
5. **Convergence**: Iterative refinement

## 📊 Data Format

### City Data (`cityData.txt`)
```
CityID X_Coordinate Y_Coordinate
1      170.0        85.0
2      166.0        88.0
...
```

### Distance Matrix (`intercityDistance.txt`)
```
0    8   39  37  ...
8    0   45  47  ...
39   45  0   9   ...
...
```

## 🎓 Academic Use

This project is suitable for:
- Algorithm comparison studies
- Optimization research
- Educational demonstrations
- Benchmark testing
- Visualization examples

## 📄 Dependencies

- `numpy` - Numerical computations
- `pandas` - Data handling
- `matplotlib` - Plotting and visualizations
- `seaborn` - Statistical visualizations
- `Pillow` - GIF animation support

## 🔄 Extending the Project

### Add New Algorithms
1. Create new class in `src/` (e.g., `ant_colony.py`)
2. Implement `__init__` and `solve()` methods
3. Add to comparison in `main.py`

### Custom Visualizations
All visualization methods are in `visualizer.py`:
- `plot_cities_map()` - City overview
- `plot_route_enhanced()` - Route with statistics
- `plot_route_3d()` - 3D visualization
- `create_animated_route()` - GIF animation
- `plot_convergence()` - Convergence curves
- `plot_comparison_bar()` - Algorithm comparison
- `create_distance_heatmap()` - Distance matrix
- `create_comprehensive_report()` - Full dashboard

### Add Custom Data
Replace `cityData.txt` and `intercityDistance.txt` with your data following the same format.

## 📞 Support

For issues or questions:
1. Check this README
2. Review the code comments
3. Verify all dependencies are installed
4. Ensure you're in the virtual environment

## 🎉 Quick Start Example

```bash
# Complete workflow
cd TSP_Project
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd src
python main.py

# Check results
open ../results/cities_overview.png
open ../results/algorithm_comparison.png
open ../results/start_city_0/ga_route_enhanced.png
```

## 📝 Output Example

```
🚀 TSP PROJECT - EVOLUTIONARY ALGORITHMS

📂 Loading data...
✓ 42 cities loaded
✓ Distance matrix created (42x42)

🎨 Creating initial visualizations...
   └ Cities overview map...
   └ Distance matrix heatmap...

📍 Analyzing 42 cities with 5 starting points: [0, 8, 16, 25, 33]

📍 SCENARIO 1/5: Start City = 0

🧬 Running Genetic Algorithm...
   Generation 0: Best distance = 2635.00
   Generation 50: Best distance = 1408.00
   ...

🐝 Running Particle Swarm Optimization...
   Iteration 0: Best distance = 2410.00
   ...

📊 RESULTS:
   GA  → Distance: 1119.00 km | Time: 0.30s
   PSO → Distance: 1652.00 km | Time: 0.15s
   🏆 Winner: GA (by 533.00 km)

[... continues for all start cities ...]

📊 FINAL STATISTICS
GA  → Wins: 4/5 | Avg Distance: 1205.40 km
PSO → Wins: 1/5 | Avg Distance: 1642.80 km

🏆 Overall Winner: Genetic Algorithm

✅ ANALYSIS COMPLETE!
```

---

**Created for impressive TSP analysis and visualization** 🎨🚀

**Happy optimizing!** 🧬🐝
