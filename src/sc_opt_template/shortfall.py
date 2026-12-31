def shortfall(supply: float, demand: float) -> float:
    if supply >= 0 and demand >= 0:
        if supply <= demand:
            return demand - supply
        else:
            return 0
    else:
        raise ValueError(f"Supply={supply} or Demand={demand} cannot be negative")
