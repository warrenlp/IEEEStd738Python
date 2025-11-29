"""
Main script for IEEE Std 738 calculations.
"""

from .config import IEEEConfig
from .data_entry import read_input_file
from .solar_heat_gain import calc_solar_heat_gain
from .thermal_coefficients import calc_thermal_coefficients
from .selector import run_nselect


def run_ieee_std_738(filename=None):
    """
    Run IEEE Std 738 calculation.

    Args:
        filename: Optional input filename. If not provided, uses default from config.

    Returns:
        config: IEEEConfig instance with calculation results
    """
    # Initialize variables and arrays (line 870)
    config = IEEEConfig()

    # Override filename if provided
    if filename:
        config.FILENAME = filename

    # Load data from input file (line 880, GOSUB 8000)
    read_input_file(config)

    # Calculate conductor solar heat gain (line 1150, GOSUB 5000)
    calc_solar_heat_gain(config)

    # Calculate thermal coefficients and wind correction (line 1190, GOSUB 9000)
    calc_thermal_coefficients(config)

    # Run selected calculation (line 1230)
    run_nselect(config)

    return config


def main():
    """Main entry point for command-line usage."""
    import sys

    # Allow specifying input file as command-line argument
    filename = None
    if len(sys.argv) > 1:
        filename = sys.argv[1]

    # Run calculation
    config = run_ieee_std_738(filename)

    # Print summary results
    print("\n" + "=" * 60)
    print("IEEE Std 738 Calculation Results")
    print("=" * 60)
    print(f"Conductor: {config.CONDSTR}")
    print(f"NSELECT: {config.NSELECT}")

    if config.NSELECT == 1:
        print(f"\nGiven Current: {config.XIPRELOAD} A")
        print(f"Calculated Conductor Temperature: {config.TCDR:.2f} °C")
    elif config.NSELECT == 2:
        print(f"\nGiven Conductor Temperature: {config.TCDRPRELOAD} °C")
        print(f"Calculated Thermal Rating (Ampacity): {config.TR:.2f} A")
    elif config.NSELECT == 3:
        print(f"\nTransient Conductor Temperature Calculation")
        if config.IORTPRELOAD == 1:
            print(f"Pre-step Current: {config.XIPRELOAD} A")
        else:
            print(f"Pre-step Temperature: {config.TCDRPRELOAD} °C")
        print(f"Step Current: {config.XISTEP} A")
        print(f"Time Duration: {config.TT} seconds")
        print(f"Time Step: {config.DELTIME} seconds")
        print(f"\nFinal Conductor Temperature: {config.TCDR:.2f} °C")
        print(f"Number of Time Steps: {config.KTIMEMAX}")
        print(f"\nTemperature vs Time Profile:")
        print(f"{'Time (s)':>12} {'Temperature (°C)':>18}")
        print("-" * 32)
        # Display first few, middle, and last few points
        for i in range(min(5, config.KTIMEMAX + 1)):
            print(f"{config.TIME[i]:12.2f} {config.ATCDR[i]:18.2f}")
        if config.KTIMEMAX > 10:
            print("            ...")
            mid = config.KTIMEMAX // 2
            print(f"{config.TIME[mid]:12.2f} {config.ATCDR[mid]:18.2f}")
            print("            ...")
            for i in range(max(0, config.KTIMEMAX - 4), config.KTIMEMAX + 1):
                print(f"{config.TIME[i]:12.2f} {config.ATCDR[i]:18.2f}")
    elif config.NSELECT == 4:
        print(f"\nTransient Thermal Rating Calculation")
        if config.IORTPRELOAD == 1:
            print(f"Pre-step Current: {config.XIPRELOAD} A")
        else:
            print(f"Pre-step Temperature: {config.TCDRPRELOAD} °C")
        print(f"Maximum Conductor Temperature: {config.TCDRMAX} °C")
        print(f"Time Duration: {config.TT} seconds")
        print(f"Time Step: {config.DELTIME} seconds")
        print(f"\nCalculated Step Current: {config.XISTEP:.2f} A")
        print(f"Final Conductor Temperature: {config.TCDR:.2f} °C")
        print(f"Number of Time Steps: {config.KTIMEMAX}")

    print(f"\nWeather Conditions:")
    print(f"Ambient Temperature: {config.TAMB} °C")
    print(f"Wind Speed: {config.VWIND} m/s")
    print(f"Wind Angle: {config.WINDANG_DEG}°")

    if config.QS is not None and config.QR is not None and config.QC is not None:
        print(f"\nHeat Balance (at final state):")
        print(f"Solar Heat Gain (QS): {config.QS:.4f} W/m")
        print(f"Radiative Heat Loss (QR): {config.QR:.4f} W/m")
        print(f"Convective Heat Loss (QC): {config.QC:.4f} W/m")

    print("=" * 60)


if __name__ == "__main__":
    main()
