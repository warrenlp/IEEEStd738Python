"""
Data entry module for reading IEEE Std 738 input files.
"""


def read_input_file(config):
    """
    Read input data from file and populate config object.

    Args:
        config: IEEEConfig instance to populate with data
    """
    def read_line_value(f, dtype=float):
        """Read a line and extract the first value."""
        line = f.readline().strip()
        parts = line.split()
        if dtype == str:
            # Extract string in quotes
            if '"' in line:
                start = line.index('"') + 1
                end = line.index('"', start)
                return line[start:end]
            return parts[0] if parts else ""
        elif dtype == int:
            return int(parts[0])
        else:
            return float(parts[0])

    def read_line_values(f, count, dtype=float):
        """Read a line and extract multiple values."""
        line = f.readline().strip()
        parts = line.split()
        values = [dtype(parts[i]) for i in range(count)]
        return values if count > 1 else values[0]

    with open(config.FILENAME, 'r') as f:
        # Read NSELECT value
        config.NSELECT = read_line_value(f, int)

        # Read parameters based on NSELECT
        if config.NSELECT == 1:
            config.XIPRELOAD = read_line_value(f, int)
        elif config.NSELECT == 2:
            config.TCDRPRELOAD = read_line_value(f, float)
        elif config.NSELECT in [3, 4]:
            config.IORTPRELOAD = read_line_value(f, int)
            if config.IORTPRELOAD == 1:
                config.XIPRELOAD = read_line_value(f, int)
            elif config.IORTPRELOAD == 2:
                config.TCDRPRELOAD = read_line_value(f, int)

            if config.NSELECT == 4:
                config.TCDRMAX = read_line_value(f, int)
            else:
                config.TCDRMAX = 1000

            if config.NSELECT == 3:
                config.XISTEP = read_line_value(f, int)

            config.SORM = read_line_value(f, int)
            config.TT = read_line_value(f, int)
            config.DELTIME = read_line_value(f, int)

            if config.SORM == 1:
                config.TT = config.TT * 60

        # Weather Data
        config.TAMB = float(read_line_value(f, int))
        config.VWIND = read_line_value(f, float)
        config.WINDANG_DEG = read_line_value(f, float)

        # Conductor Data
        config.CONDSTR = read_line_value(f, str)
        config.D = read_line_value(f, float)

        # Temperature range and resistance
        temp_values = read_line_values(f, 2, float)
        config.TLO = temp_values[0]
        config.THI = temp_values[1]

        resist_values = read_line_values(f, 2, float)
        config.RLO = resist_values[0] / 1000
        config.RHI = resist_values[1] / 1000

        # Conductor data specific to Transient Calcs
        if config.NSELECT in [3, 4]:
            config.HNH = read_line_value(f, int)
            if config.HNH == 1:
                config.HEATOUT = read_line_value(f, float)
                config.HEATCORE = 0
            elif config.HNH == 2:
                heat_values = read_line_values(f, 2, float)
                config.HEATOUT = heat_values[0]
                config.HEATCORE = heat_values[1]
            config.HEATCAP = config.HEATOUT + config.HEATCORE

        # Solar Heating Data
        emiss_values = read_line_values(f, 2, float)
        config.EMISS = emiss_values[0]
        config.ABSORP = emiss_values[1]
        config.CDR_ELEV = read_line_value(f, float)
        config.Z1_DEG = read_line_value(f, float)

        # Specify Latitude and Sun Time
        config.CDR_LAT_DEG = read_line_value(f, float)

        # Read sun time and day
        line = f.readline().strip()
        parts = line.split()
        config.SUN_TIME = float(parts[0])
        config.NDAY = int(parts[1])

        # Read air clarity
        line = f.readline().strip()
        parts = line.split()
        config.A3 = float(parts[0])
        # Extract string in quotes if present
        if '"' in line:
            start = line.index('"') + 1
            end = line.index('"', start)
            config.BSTR = line[start:end]
