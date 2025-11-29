# IEEE Std 738 Python

Python implementation of IEEE Standard 738 for calculating the current-temperature relationship of bare overhead conductors.

## Overview

This project is a Python implementation of IEEE Std 738. It provides calculations for:

1. **Steady-state conductor temperature** given current (NSELECT=1)
2. **Steady-state thermal rating (ampacity)** given conductor temperature (NSELECT=2)
3. **Transient conductor temperature** calculations (NSELECT=3)
4. **Transient thermal rating** calculations (NSELECT=4)

The code modernizes the original QuickBASIC appendix code from IEEE Std 738 into Python.

## Project Structure

```
IEEEStd738Python/
├── ieee_std738/
│   ├── __init__.py              # Package initialization
│   ├── config.py                # Configuration and variable initialization
│   ├── data_entry.py            # Input file reading
│   ├── solar_heat_gain.py       # Solar heat gain calculations
│   ├── thermal_coefficients.py  # Thermal coefficient calculations
│   ├── thermal_rating.py        # Thermal rating (ampacity) calculations
│   ├── iteration.py             # Mueller's iteration method
│   ├── transient.py             # Transient temperature calculations
│   ├── selector.py              # Computation type selector
│   └── main.py                  # Main execution script
├── data/
│   ├── SSCondTemp.txt           # Steady-state conductor temperature input
│   ├── SSThermRatingCalc.txt    # Steady-state thermal rating input
│   ├── NumCalcTransientCondTemp.txt              # Transient temperature input
│   └── NumCalcTransientCondThermRating.txt       # Transient rating input
└── README.md
```

## Requirements

- Python 3.6 or higher
- NumPy

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install numpy
```

## Usage

### Command Line

Run the calculation with the default input file (SSCondTemp.txt):

```bash
python -m ieee_std738.main
```

Or specify a custom input file:

```bash
python -m ieee_std738.main data/SSThermRatingCalc.txt
```

### As a Module

```python
from ieee_std738.main import run_ieee_std_738

# Run with default input file
config = run_ieee_std_738()

# Run with specific input file
config = run_ieee_std_738('data/SSThermRatingCalc.txt')

# Access results
print(f"Thermal Rating: {config.TR} A")
print(f"Conductor Temperature: {config.TCDR} °C")
```

## Input File Format

Input files are text-based with values and descriptions. Example:

```
1 "NSELECT VALUE"
1000 "STEADY STATE CURRENT IN AMPERES"
40 "AMBIENT TEMP IN DEG C IS"
0.61 "WIND SPEED (M/SEC)"
90 "ANGLE BETWEEN WIND & CDR AXIS IN DEG"
"400 MM2 DRAKE 26/7 ACSR" "CONDUCTOR DESCRIPTION"
28.12 "CONDUCTOR DIAMETER (MM)"
25 75 "MIN & MAX CDR TEMP IN DEG C"
0.07284 0.08689 "MIN & MAX CDR RAC (OHMS/KM)"
0.8 0.8 "COEF OF EMISS AND SOLAR ABSORP"
0. "CDR ELEV ABOVE SEA LEVEL IN METERS"
90 "CDR DIRECTION CW RELATIVE TO NORTH"
30 "CDR LATITUDE IN DEGREES"
11 161 "SOLAR HOUR 14 = 2PM OR 99(NO SUN) & DAY OF THE YEAR"
0 "CLEAR" "AIR CLARITY- CLEAR(0), INDUST(1)"
```

## NSELECT Options

- **NSELECT=1**: Calculate conductor temperature for a given steady-state current
- **NSELECT=2**: Calculate thermal rating (ampacity) for a given conductor temperature
- **NSELECT=3**: Calculate transient conductor temperature
- **NSELECT=4**: Calculate transient thermal rating

## Key Calculations

### Heat Balance Equation

The fundamental heat balance equation for overhead conductors:

```
I²R = QC + QR - QS
```

Where:
- I²R = Joule heating from current
- QC = Convective heat loss
- QR = Radiative heat loss
- QS = Solar heat gain

### Thermal Rating (Ampacity)

The maximum allowable current is calculated from:

```
I = √((QC + QR - QS) / R)
```

### Convective Heat Loss

Both natural and forced convection are considered, with corrections for wind angle.

### Solar Heat Gain

Calculated based on:
- Solar declination
- Time of day
- Conductor orientation
- Atmospheric clarity
- Elevation

## Implementation Notes

This Python implementation follows software engineering best practices:

- Modular design with separate Python modules for each calculation type
- Object-oriented configuration management with the Config class
- NumPy arrays for efficient numerical computations (0-indexed)
- Clean separation of concerns through module imports

## References

- IEEE Std 738-2012: "IEEE Standard for Calculating the Current-Temperature Relationship of Bare Overhead Conductors"

## License

This is an educational implementation based on the IEEE Std 738 standard.

## Origin

This Python implementation is based on the IEEE Std 738 standard and reference implementations, providing a modern, Pythonic approach to overhead conductor thermal rating calculations.
