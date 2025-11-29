"""
Transient temperature calculations for IEEE Std 738.
"""

from .thermal_rating import calc_thermal_rating
from .iteration import mueller_iteration_method


def calc_cdr_temp_vs_time(config):
    """
    Calculate conductor temperature vs time for step current.

    Args:
        config: IEEEConfig instance

    Updates:
        config.ATCDR: Array of conductor temperatures over time
        config.TIME: Array of time steps
        config.KTIMEMAX: Maximum time index
    """
    FLAG = 0
    config.ATCDR[0] = config.TCDRPRELOAD
    config.TIME[0] = 0.0

    # Calculate initial thermal rating
    calc_thermal_rating(config)

    # First time step calculation
    K = 0
    config.ATCDR[K + 1] = (config.TCDR +
                           (config.W4 ** 2 * config.XISTEP ** 2 + config.QS -
                            config.QR - config.QC) * config.DELTIME / config.HEATCAP)
    config.TIME[K + 1] = config.TIME[K] + config.DELTIME
    config.TCDR = config.ATCDR[K + 1]

    # Check if initial temperature already exceeds maximum for NSELECT 3
    if config.NSELECT == 3 and config.TCDR > config.TCDRMAX:
        config.KTIMEMAX = K + 1
        return

    # Main iteration loop
    while True:
        # Calculate thermal rating at current temperature
        calc_thermal_rating(config)
        K = K + 1

        # Check for maximum iterations
        if K >= 2999:  # Allow up to 3000 points
            config.KTIMEMAX = K
            return

        # Calculate next temperature using heat balance equation
        config.ATCDR[K + 1] = (config.TCDR +
                               (config.W4 ** 2 * config.XISTEP ** 2 + config.QS -
                                config.QR - config.QC) * config.DELTIME / config.HEATCAP)
        config.TIME[K + 1] = config.TIME[K] + config.DELTIME
        config.TCDR = config.ATCDR[K + 1]

        # Check termination conditions
        if config.TIME[K] >= config.TT:
            # Reached target time
            config.KTIMEMAX = K
            break

        if config.NSELECT == 3 and config.XISTEP == 0 and config.TCDR > config.TCDRMAX:
            # For NSELECT 3, if no step current and exceeded max temp
            config.KTIMEMAX = K
            break

        # Check for short duration faults (less than 60 seconds)
        if config.TIME[K] >= 60 or FLAG == 1 or config.HEATCORE == 0 or config.TT < 60:
            if config.NSELECT == 3 and config.TCDR > config.TCDRMAX:
                config.KTIMEMAX = K
                break


def calc_transient_thermal_rating(config):
    """
    Calculate transient thermal rating (maximum current over time).
    For NSELECT=4

    Args:
        config: IEEEConfig instance

    Updates:
        config.ATCDR: Array of conductor temperatures over time
        config.TIME: Array of time steps
        config.KTIMEMAX: Maximum time index
        config.TR: Final thermal rating
    """
    # Set up for iteration to find step current
    config.NFLAG = 1
    config.AT = config.TCDRMAX

    # Use Mueller's iteration method to find the step current
    # that will bring the conductor to TCDRMAX at time TT
    mueller_iteration_method(config)

    # XISTEP now contains the calculated step current
    # Now calculate the temperature vs time using this current
    calc_cdr_temp_vs_time(config)
