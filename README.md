# Ballistics Calculator Game

A physics-based ballistics calculator that solves the inverse trajectory problem. Enter your target coordinates and initial velocity, and the game calculates the required launch angles to hit the target.

## 🎯 Features

- **Inverse Ballistics**: Input target coordinates, get launch angles
- **Real Physics**: Uses actual gravity (9.81 m/s²) and ballistics equations
- **Dual Solutions**: Calculates both low-angle and high-angle trajectories
- **Visual Trajectories**: See predicted flight paths before shooting
- **Interactive Input**: Easy parameter adjustment
- **Reachability Check**: Shows when targets are impossible to hit

## 🧮 Physics

The game uses the ballistics equation to solve for launch angle θ:

```
tan(θ) = (v²±√(v⁴-g(gx²+2yv²))) / (gx)
```

Where:
- `v` = Initial velocity (m/s)
- `g` = Gravity (9.81 m/s²)
- `x` = Horizontal distance to target (m)
- `y` = Vertical distance to target (m)

## 🎮 Controls

### Input Mode:
- **V** - Set initial velocity
- **X** - Set target X coordinate  
- **Y** - Set target Y coordinate
- **Enter** - Confirm input
- **Escape** - Cancel input

### Shooting:
- **1** - Shoot with low angle trajectory
- **2** - Shoot with high angle trajectory
- **C** - Clear all arrows
- **Q** - Quit game

## 🚀 How to Run

### Prerequisites
- Python 3.x
- pygame

### Installation
```bash
pip install pygame
```

### Run the Game
```bash
python ballistics_calculator_game.py
```

## 📊 Example Usage

1. **Set Parameters**:
   - Press `V` and enter initial velocity (e.g., 50 m/s)
   - Press `X` and enter target distance (e.g., 30 meters)
   - Press `Y` and enter target height (e.g., 5 meters)

2. **View Solutions**:
   - Game automatically calculates required angles
   - Blue line shows low-angle trajectory
   - Purple line shows high-angle trajectory

3. **Test Your Shot**:
   - Press `1` for low-angle shot
   - Press `2` for high-angle shot
   - Watch the arrow follow the predicted path

## 🎓 Educational Value

This game demonstrates:
- **Projectile Motion Physics**
- **Quadratic Equation Solutions**
- **Ballistics Calculations**
- **Trajectory Optimization**
- **Real-world Applications** (artillery, sports, etc.)

## 🔧 Technical Details

- **Language**: Python 3
- **Graphics**: Pygame
- **Physics Engine**: Custom ballistics implementation
- **Coordinate System**: Metric units (meters, m/s)
- **Frame Rate**: 60 FPS

## 📝 License

MIT License - Feel free to use and modify!

## 🤝 Contributing

Feel free to submit issues or pull requests to improve the game!
