from decimal import Decimal, ROUND_HALF_EVEN, getcontext
from typing import Union

getcontext().prec = 28

FEE_RATE = Decimal("0.014")
FEE_FIXED = Decimal("0.30")
MIN_PAYOUT = Decimal("1.00")

def _dec(x: Union[Decimal, float, int, str]) -> Decimal:
    return x if isinstance(x, Decimal) else Decimal(str(x))

def convert(amount: float, fx_rate: float) -> Decimal:
    """Convierte `amount` desde moneda origen a destino aplicando comisión
    y redondeo bancario (ROUND_HALF_EVEN) a 2 decimales.

    Raises:
        ValueError: si amount <= 0 o fx_rate <= 0, o si el neto < MIN_PAYOUT
    Returns:
        Decimal: monto neto en moneda destino con 2 decimales
    """
    if amount is None or fx_rate is None:
        raise ValueError("amount and fx_rate must be provided")
    try:
        a = _dec(amount)
        r = _dec(fx_rate)
    except Exception:
        raise ValueError("amount and fx_rate must be numeric")

    if a <= 0 or r <= 0:
        raise ValueError("amount and fx_rate must be greater than 0")

    gross = a * r
    fee = (gross * FEE_RATE) + FEE_FIXED
    net = gross - fee

    # Redondeo bancario (half-to-even) a 2 decimales
    quant = Decimal("0.01")
    net_rounded = net.quantize(quant, rounding=ROUND_HALF_EVEN)

    if net_rounded < MIN_PAYOUT:
        raise ValueError("Below minimum payout")

    return net_rounded
