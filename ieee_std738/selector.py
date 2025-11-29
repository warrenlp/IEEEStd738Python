"""
Computation selector for IEEE Std 738.
"""

from .iteration import mueller_iteration_method
from .thermal_rating import calc_thermal_rating
from .transient import calc_cdr_temp_vs_time, calc_transient_thermal_rating


def run_nselect(config):
    """
    Select which type of computation to perform based on NSELECT value.

    Args:
        config: IEEEConfig instance

    NSELECT values:
        1: Calculate conductor temperature given current (steady state)
        2: Calculate thermal rating given conductor temperature (steady state)
        3: Calculate transient conductor temperature
        4: Calculate transient thermal rating
    """
    if config.NSELECT == 1:
        # Calculate conductor temperature given current
        config.XIDUMMY = config.XIPRELOAD
        config.NFLAG = 0
        mueller_iteration_method(config)

    elif config.NSELECT == 2:
        # Calculate thermal rating given conductor temperature
        config.TCDR = config.TCDRPRELOAD
        calc_thermal_rating(config)

    elif config.NSELECT == 3:
        # Transient conductor temperature calculation
        # If pre-step was given as current, calculate initial temperature
        if config.IORTPRELOAD == 1:
            config.XIDUMMY = config.XIPRELOAD
            config.NFLAG = 0
            mueller_iteration_method(config)
            config.TCDRPRELOAD = config.TCDR
        # Calculate temperature vs time for a given step current
        calc_cdr_temp_vs_time(config)

    elif config.NSELECT == 4:
        # Transient thermal rating calculation
        # If pre-step was given as current, calculate initial temperature
        if config.IORTPRELOAD == 1:
            config.XIDUMMY = config.XIPRELOAD
            config.NFLAG = 0
            mueller_iteration_method(config)
            config.TCDRPRELOAD = config.TCDR
        # Find maximum step current that keeps conductor below max temperature
        calc_transient_thermal_rating(config)
