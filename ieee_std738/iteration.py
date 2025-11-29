"""
Iteration methods for IEEE Std 738 calculations.
Implements Mueller's iteration method, initial bounds estimation,
and temperature/current iteration algorithms.
"""

import math
from .thermal_rating import calc_thermal_rating


def calc_cdr_temp_vs_time_for_iteration(config):
    """
    Calculate conductor temperature vs time for a given step current.
    This is a simplified version used during iteration for NSELECT=4.

    Args:
        config: IEEEConfig instance

    Updates:
        config.TCDR: Final conductor temperature
    """
    from .thermal_rating import calc_thermal_rating

    # Initialize
    config.ATCDR[0] = config.TCDRPRELOAD
    config.TIME[0] = 0.0
    config.TCDR = config.TCDRPRELOAD

    # Calculate initial thermal rating
    calc_thermal_rating(config)

    # Iterate through time steps
    K = 0
    while config.TIME[K] < config.TT and K < 2999:
        # Calculate next temperature using heat balance equation
        config.ATCDR[K + 1] = (config.TCDR +
                               (config.W4 ** 2 * config.XISTEP ** 2 + config.QS -
                                config.QR - config.QC) * config.DELTIME / config.HEATCAP)
        config.TIME[K + 1] = config.TIME[K] + config.DELTIME
        config.TCDR = config.ATCDR[K + 1]

        # Calculate thermal rating at new temperature
        calc_thermal_rating(config)

        K = K + 1

    config.KTIMEMAX = K


def iterate_to_find_cond_temp(config):
    """
    Iterate to find conductor temperature given current.

    Args:
        config: IEEEConfig instance

    Updates:
        config.TEMP: Temporary value for iteration
    """
    if config.NFLAG == 0:
        # Steady-state calculation: find temperature for given current
        config.TCDR = config.X
        calc_thermal_rating(config)
        config.TEMP = config.XIDUMMY - config.TR
        return
    elif config.NFLAG == 1:
        # Transient calculation: find step current for given max temperature
        config.XISTEP = config.X
        # Calculate transient temperature response
        calc_cdr_temp_vs_time_for_iteration(config)

    # Calculate error for iteration
    if config.TCDRPRELOAD <= config.TCDRMAX:
        config.TEMP = config.TCDRMAX - config.TCDR
    else:
        config.TEMP = config.TCDR - config.TCDRMAX


def guess_initial_bounds(config):
    """
    Guess initial bounds for iteration.

    Args:
        config: IEEEConfig instance

    Updates:
        config.XLI: Left bound
        config.XRI: Right bound
    """
    DIV = 10.0
    if config.NFLAG == 0:
        XLO = config.TAMB
        XHI = 1000.0
    elif config.NFLAG == 1:
        XLO = 0.0
        XHI = 10 * config.AT

    CHA = (XHI - XLO) / DIV
    NUM = int(DIV)
    config.X = XLO

    iterate_to_find_cond_temp(config)
    FO = config.TEMP

    jump = False
    for JK in range(1, NUM + 1):
        config.X = XLO + JK * CHA
        iterate_to_find_cond_temp(config)
        FF = config.TEMP
        if (math.copysign(1, FF) + math.copysign(1, FO)) == 0:
            jump = True
            break
        FO = FF

    if jump:
        config.XRI = config.X
        config.XLI = config.X - CHA
    else:
        config.XLI = XLO
        config.XRI = XHI


def mueller_iteration_method(config):
    """
    Mueller's iteration method for finding conductor temperature.

    This implements Mueller's method (a variant of the secant method)
    to find the conductor temperature that satisfies the heat balance equation.

    Args:
        config: IEEEConfig instance
    """
    config.XLI = 0
    config.XRI = 0
    config.EPS = 0.049
    config.IEND = 20
    config.X = 0

    guess_initial_bounds(config)

    # Mueller's method iteration
    # Initialize three points
    X0 = config.XLI
    config.X = X0
    iterate_to_find_cond_temp(config)
    F0 = config.TEMP

    X1 = config.XRI
    config.X = X1
    iterate_to_find_cond_temp(config)
    F1 = config.TEMP

    X2 = (X0 + X1) / 2
    config.X = X2
    iterate_to_find_cond_temp(config)
    F2 = config.TEMP

    # Iterate using Mueller's method
    for iteration in range(config.IEND):
        # Check convergence
        if abs(F2) < config.EPS:
            config.TCDR = X2
            break

        # Calculate coefficients for quadratic interpolation
        Q = (X2 - X1) / (X1 - X0)
        A = Q * F2 - Q * (1 + Q) * F1 + Q * Q * F0
        B = (2 * Q + 1) * F2 - (1 + Q) * (1 + Q) * F1 + Q * Q * F0
        C = (1 + Q) * F2

        if B * B - 4 * A * C >= 0:
            # Use quadratic formula
            if B >= 0:
                X3 = X2 - (X2 - X1) * (2 * C) / (B + math.sqrt(B * B - 4 * A * C))
            else:
                X3 = X2 - (X2 - X1) * (2 * C) / (B - math.sqrt(B * B - 4 * A * C))
        else:
            # Fall back to secant method
            if abs(F2 - F1) > 1e-10:
                X3 = X2 - F2 * (X2 - X1) / (F2 - F1)
            else:
                break

        # Update points
        X0 = X1
        F0 = F1
        X1 = X2
        F1 = F2
        X2 = X3

        config.X = X2
        iterate_to_find_cond_temp(config)
        F2 = config.TEMP

    config.TCDR = X2
