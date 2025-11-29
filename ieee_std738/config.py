"""
Configuration and variable initialization for IEEE Std 738 calculations.
"""

import numpy as np
import math


class IEEEConfig:
    """Container for all IEEE Std 738 calculation variables."""

    def __init__(self):
        """Initialize all variables and arrays."""
        # Arrays for transient calculations
        self.ATCDR = np.zeros(1000)  # Array for conductor temperature
        self.TIME = np.zeros(1000)    # Array for time steps

        # Flags and control variables
        self.FLAG1 = 0
        self.XIDUMMY = 0
        self.XIPRELOAD = 0
        self.XISTEP = 0
        self.TCDR = 0
        self.TCDRPRELOAD = 0
        self.DELTIME = 0
        self.FS1 = 0
        self.FS2 = 0
        self.FS3 = 0
        self.NFLAG = 0
        self.PIANG = math.pi / 180  # Degrees to radians conversion
        self.DEBUG = 0

        # Default input filename
        self.FILENAME = 'data/SSCondTemp.txt'  # NSELECT=1
        # Other options:
        # 'data/SSThermRatingCalc.txt'  # NSELECT=2
        # 'data/NumCalcTransientCondTemp.txt'  # NSELECT=3
        # 'data/NumCalcTransientCondThermRating.txt'  # NSELECT=4

        # Variables to be loaded from input file
        self.NSELECT = None
        self.IORTPRELOAD = None
        self.TCDRMAX = None
        self.SORM = None
        self.TT = None
        self.TAMB = None
        self.VWIND = None
        self.WINDANG_DEG = None
        self.CONDSTR = None
        self.D = None  # Conductor diameter
        self.TLO = None  # Low temperature for resistance
        self.THI = None  # High temperature for resistance
        self.RLO = None  # Low resistance
        self.RHI = None  # High resistance
        self.HNH = None
        self.HEATOUT = None
        self.HEATCORE = None
        self.HEATCAP = None
        self.EMISS = None  # Emissivity
        self.ABSORP = None  # Solar absorptivity
        self.CDR_ELEV = None  # Conductor elevation
        self.Z1_DEG = None  # Conductor direction
        self.CDR_LAT_DEG = None  # Conductor latitude
        self.SUN_TIME = None
        self.NDAY = None  # Day of year
        self.A3 = None  # Air clarity
        self.BSTR = None  # Air clarity string

        # Calculated variables (set by various functions)
        self.QS = None  # Solar heat gain
        self.QR = None  # Radiative heat loss
        self.QC = None  # Convective heat loss
        self.TR = None  # Thermal rating (ampacity)
        self.B = None   # Resistance slope
        self.B1 = None  # Resistance intercept
        self.YC = None  # Wind angle correction factor
        self.W4 = None  # Sqrt of conductor resistance
        self.TEMP = None  # Temporary variable for iteration
        self.XLI = None
        self.XRI = None
        self.EPS = None
        self.IEND = None
        self.X = None
        self.XLO = None
        self.XHI = None
        self.AT = None
        self.KTIMEMAX = None
