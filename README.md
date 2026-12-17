# DAE Project - Energy Data Analysis

## Overview
This project analyzes energy consumption data from a smart home environment. It includes data preprocessing, time-based analysis, statistical analysis using NumPy, streaming data simulation, moving average calculations, anomaly detection, and data visualization.

## Dataset
The project uses the `energydata_complete.csv` dataset, which contains:
- Timestamps (date)
- Energy consumption (Appliances, lights)
- Temperature and humidity readings from multiple sensors (T1-T9, RH_1-RH_9)
- Outdoor weather data (T_out, Press_mm_hg, RH_out, Windspeed, Visibility, Tdewpoint)
- Additional features (rv1, rv2)

## Project Structure

| File | Description |
|------|-------------|
| `code_000.py` | Google Colab drive mount |
| `code_002.py` - `code_011.py` | Data loading, exploration, and preprocessing |
| `markdown_013.md` | Time-based analysis section |
| `code_014.py` - `code_018.py` | Time-based analysis (hourly energy consumption) |
| `markdown_019.md` | NumPy statistical analysis section |
| `code_020.py` - `code_021.py` | NumPy statistical analysis |
| `markdown_022.md` | Streaming data simulation section |
| `code_023.py` - `code_025.py` | Streaming data simulation and running average |
| `markdown_026.md` | Moving Average & Anomaly Detection section |
| `code_027.py` - `code_030.py` | Moving average and anomaly detection |
| `markdown_031.md` | Visualization section |
| `code_032.py` - `code_040.py` | Data visualization with Matplotlib |

## Requirements
- Python 3.x
- pandas
- numpy
- matplotlib

## Installation

1. Install Git (if not already installed):

### Windows:
- Download Git from [https://git-scm.com/download/win](https://git-scm.com/download/win)
- Run the installer and follow the prompts
- After installation, open **Git Bash** or **Command Prompt**

2. Clone or download this repository to your local machine.

3. Install the required Python packages:
```bash
pip install pandas numpy matplotlib
```

## How to Run

1. Place the `energydata_complete.csv` file in the project directory.
2. Run each Python script individually:
```bash
python code_000.py
python code_002.py
python code_003.py
# ... and so on
```

Or run all scripts in sequence:
```bash
for f in code_*.py; do python "$f"; done
```

## Key Findings

- **Peak Energy Hour**: 18:00 (6 PM) with 156,670 units
- **Minimum Energy Hour**: 03:00 (3 AM) with 39,650 units
- **Mean Energy Consumption**: 97.69 units
- **Median Energy Consumption**: 60.0 units
- **Maximum Energy Consumption**: 1,080 units
- **Minimum Energy Consumption**: 10 units
- **Anomalies Detected**: 1,131 data points above threshold

## License
This project is for educational purposes.
