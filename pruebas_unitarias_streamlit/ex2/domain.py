import math

def reorder_point(daily_demand: float, lead_time_days: float, sigma_demand: float, z: float) -> int:
    """Calcula el punto de reorden (ROP) usando:
    - lt = ceil(lead_time_days)
    - base = daily_demand * lt
    - safety = z * sigma_demand * sqrt(lt)
    - ROP = ceil(base + safety), no negativo
    Valida que los parámetros sean >= 0.
    """
    params = [daily_demand, lead_time_days, sigma_demand, z]
    if any(p is None for p in params):
        raise ValueError("All parameters must be provided")
    try:
        dd = float(daily_demand)
        lt_days = float(lead_time_days)
        sigma = float(sigma_demand)
        z_val = float(z)
    except Exception:
        raise ValueError("Parameters must be numeric")

    if dd < 0 or lt_days < 0 or sigma < 0 or z_val < 0:
        raise ValueError("Parameters must be >= 0")

    lt = math.ceil(lt_days)
    base = dd * lt
    safety = z_val * sigma * math.sqrt(lt)
    rop = math.ceil(base + safety)
    return max(0, rop)
