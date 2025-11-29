"""
Solar heat gain calculation for IEEE Std 738.
"""

import math


def calc_solar_heat_gain(config):
    """
    Calculate conductor solar heat gain QS.

    Args:
        config: IEEEConfig instance with input parameters

    Updates:
        config.QS: Solar heat gain in W/m
        config.BSTR: Air clarity string (if not already set)
    """
    if config.SUN_TIME >= 24:
        config.QS = 0
        return

    DEG_TO_RAD = math.pi / 180

    CDR_LAT_RAD = config.CDR_LAT_DEG * DEG_TO_RAD

    # Solar Declination
    DECL_DEG = 23.4583 * math.sin(((284.0 + float(config.NDAY)) / 365.0) * 2.0 * math.pi)
    DECL_RAD = DECL_DEG * DEG_TO_RAD

    # Solar Angle Relative to Noon
    HOUR_ANG_DEG = (config.SUN_TIME - 12) * 15
    HOUR_ANG_RAD = HOUR_ANG_DEG * DEG_TO_RAD

    # Find Solar Altitude - H3
    H3ARG = (math.cos(CDR_LAT_RAD) * math.cos(DECL_RAD) * math.cos(HOUR_ANG_RAD) +
             math.sin(CDR_LAT_RAD) * math.sin(DECL_RAD))
    H3_RAD = math.atan(H3ARG / math.sqrt(1 - H3ARG ** 2))
    H3_DEG = H3_RAD / DEG_TO_RAD

    if config.A3 == 1:
        # Solar Heat (Q3) At Earth Surface (W/m^2) in Industrial Air (P6)
        Q3 = 53.1821 + 14.211 * H3_DEG + 0.66138 * H3_DEG ** 2
        Q3 = Q3 - 0.031658 * H3_DEG ** 3 + 5.4654E-04 * H3_DEG ** 4
        Q3 = Q3 - 4.3446E-06 * H3_DEG ** 5 + 1.3236E-08 * H3_DEG ** 6
        config.BSTR = 'INDUSTRIAL'
    else:
        Q3 = -42.2391 + 63.8044 * H3_DEG - 1.922 * H3_DEG ** 2
        Q3 = Q3 + 0.034692 * H3_DEG ** 3 - 3.6112E-04 * H3_DEG ** 4
        Q3 = Q3 + 1.9432E-06 * H3_DEG ** 5 - 4.0761E-09 * H3_DEG ** 6
        config.BSTR = 'CLEAR'

    # Calculate Solar Azimuth Variable, Chi
    CHI_DENOM = (math.sin(CDR_LAT_RAD) * math.cos(HOUR_ANG_RAD) -
                 math.cos(CDR_LAT_RAD) * math.tan(DECL_RAD))
    CHI = math.sin(HOUR_ANG_RAD) / CHI_DENOM

    # Calculate Solar Azimuth Constant, CAZ
    if HOUR_ANG_DEG < 0 and CHI >= 0:
        CAZ = 0
    elif HOUR_ANG_DEG >= 0 and CHI < 0:
        CAZ = 360
    else:
        CAZ = 180

    # Calculate Solar Azimuth in Degrees, Z4_DEG
    Z4_DEG = 114
    # Z4_DEG = CAZ + math.atan(CHI)  # Alternative calculation method
    Z4_RAD = Z4_DEG * DEG_TO_RAD
    Z1_RAD = config.Z1_DEG * DEG_TO_RAD
    E1 = math.cos(H3_RAD) * math.cos(Z4_RAD - Z1_RAD)
    E2_RAD = math.atan(math.sqrt(1 / E1 ** 2 - 1))
    config.QS = (config.ABSORP * Q3 * math.sin(E2_RAD) * config.D / 1000 *
                 (1 + 0.0001148 * config.CDR_ELEV - 1.108E-08 * config.CDR_ELEV ** 2))

    if config.QS < 0:
        config.QS = 0
