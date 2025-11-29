"""
Thermal rating calculation for IEEE Std 738.
"""

import math


def calc_thermal_rating(config):
    """
    Calculate thermal rating (ampacity) given conductor temperature and weather conditions.

    Args:
        config: IEEEConfig instance with parameters

    Updates:
        config.QR: Radiative heat loss (W/m)
        config.QC: Convective heat loss (W/m)
        config.TR: Thermal rating/ampacity (Amperes)
        config.W4: Square root of conductor resistance
    """
    print(f'Trying a TCDR of {config.TCDR} Deg C')

    # Calculate conductor Heat Loss (QR) by Radiation (W/m)
    T3 = config.TCDR + 273
    T4 = config.TAMB + 273
    config.QR = (0.0178 * config.EMISS * config.D *
                 ((float(T3) / 100) ** 4 - (float(T4) / 100) ** 4))

    # Calculate conductor heat loss by Convection (W/m)
    T5 = (float(config.TCDR) + float(config.TAMB)) / 2.0
    U1 = 1.458E-06 * (float(T5) + 273) ** 1.5 / (float(T5) + 383.4)
    P1 = ((1.2932 - 0.0001525 * config.CDR_ELEV + 6.379E-09 * config.CDR_ELEV ** 2) /
          (1 + 0.00367 * float(T5)))
    K1 = 0.02424 + 7.477E-05 * T5 - 4.407E-09 * T5 ** 2

    if config.DEBUG == 0:
        print(f'U1,P1,K1 = {U1},{P1},{K1}')

    # Calculate Conductor Heat Loss (QC) by Natural Convection (W/m)
    if (config.TCDR - config.TAMB) < 0:
        config.TCDR = config.TAMB + 0.1

    config.QC = (0.0205 * float(P1) ** 0.5 * config.D ** 0.75 *
                 (float(config.TCDR) - float(config.TAMB)) ** 1.25)

    if config.VWIND != 0:
        # Calculate conductor Heat Loss (QCF) by forced Convection (W/m)
        Z = config.D * P1 * config.VWIND / U1
        Q1 = 0.0119 * float(Z) ** 0.6 * float(K1) * (float(config.TCDR) - float(config.TAMB))
        Q2 = ((1.01 + 0.0372 * float(Z) ** 0.52) * float(K1) *
              (float(config.TCDR) - float(config.TAMB)))

        if (Q1 - Q2) <= 0:
            QCF = Q1
        else:
            QCF = Q2

        QCF = QCF * config.YC

        # Select larger of Convective Heat Losses (QC VERSUS QCF)
        if QCF >= config.QC:
            config.QC = QCF

    # Calculate sum of steady-state flows
    R5 = -config.QS + config.QC + config.QR

    # Calculate sqrt of Conductor Resistance in Ohms/m
    config.W4 = math.sqrt(config.B1 + config.B * config.TCDR)

    if R5 <= 0:
        config.TR = 0
    else:
        R4 = float(R5) ** 0.5
        # Calculate Thermal Rating (Ampacity) in Amperes
        config.TR = R4 / config.W4

    print(f'QS = {config.QS}')
    print(f'QR = {config.QR}')
    print(f'QC = {config.QC}')
    print(f'TR = {config.TR}')
