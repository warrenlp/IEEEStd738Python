"""
Thermal coefficient and wind correction calculations for IEEE Std 738.
"""

import math


def calc_thermal_coefficients(config):
    """
    Calculate thermal coefficient of resistance, heat capacity, and wind correction.

    Args:
        config: IEEEConfig instance with input parameters

    Updates:
        config.B: Resistance slope (temperature coefficient)
        config.B1: Resistance intercept
        config.YC: Wind angle correction factor
    """
    # Setup Linear Conductor Resistance Eq as Function of Temp
    # R = B * T + B1
    config.B = (config.RHI - config.RLO) / (config.THI - config.TLO)
    config.B1 = config.RLO - config.B * config.TLO

    # Correction Factor (YC) for Non-perpendicular Wind
    WINDANG_RAD = math.pi / 2 - config.WINDANG_DEG * config.PIANG
    config.YC = (1.194 - math.sin(WINDANG_RAD) - 0.194 * math.cos(2 * WINDANG_RAD) +
                 0.368 * math.sin(2 * WINDANG_RAD))
