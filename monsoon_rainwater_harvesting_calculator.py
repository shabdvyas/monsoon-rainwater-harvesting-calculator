"""Monsoon Rainwater Harvesting Calculator - roof catchment yield and tank sizing."""

ROOF_RUNOFF = {"concrete": 0.85, "metal sheet": 0.90, "tiles": 0.75,
               "asbestos": 0.80, "thatched": 0.55}

# Typical monsoon rainfall (mm, Jun-Sep) for sample Indian cities
CITY_MONSOON_MM = {"Sagwara": 850, "Udaipur": 650, "Jaipur": 575, "Mumbai": 2400,
                   "Delhi": 650, "Bengaluru": 900, "Chennai": 450, "Kolkata": 1600}


def harvest_litres(roof_area_m2, rainfall_mm, roof_type="concrete", efficiency=0.9):
    """1 mm of rain on 1 m2 = 1 litre, scaled by runoff and system efficiency."""
    if roof_area_m2 <= 0 or rainfall_mm < 0:
        raise ValueError("Area must be positive and rainfall non-negative")
    return roof_area_m2 * rainfall_mm * ROOF_RUNOFF[roof_type] * efficiency


def tank_size_litres(daily_use_litres, dry_days=45, safety=1.2):
    return round(daily_use_litres * dry_days * safety)


def analyse(roof_area_m2, city, roof_type, household_size, per_person_litres=40):
    rainfall = CITY_MONSOON_MM[city]
    total = harvest_litres(roof_area_m2, rainfall, roof_type)
    daily_need = household_size * per_person_litres
    days_covered = total / daily_need if daily_need else 0
    tank = tank_size_litres(daily_need)
    recharge_pits = max(1, round(roof_area_m2 / 100))
    return {"city": city, "rainfall_mm": rainfall, "total_litres": round(total),
            "daily_need": daily_need, "days_covered": round(days_covered),
            "tank_litres": tank, "recharge_pits": recharge_pits,
            "tanker_loads_saved": round(total / 5000, 1)}


def main():
    print("Monsoon Rainwater Harvesting Calculator")
    result = analyse(roof_area_m2=120, city="Sagwara", roof_type="concrete", household_size=5)
    print(f"\nHome in {result['city']}: 120 m2 concrete roof, family of 5")
    print(f"  Monsoon rainfall      : {result['rainfall_mm']} mm")
    print(f"  Harvestable water     : {result['total_litres']:,} litres per monsoon")
    print(f"  Household daily need  : {result['daily_need']} litres (non-drinking use)")
    print(f"  Days of supply        : {result['days_covered']} days")
    print(f"  Recommended tank      : {result['tank_litres']:,} litres (45 dry days + safety)")
    print(f"  Recharge pits needed  : {result['recharge_pits']}")
    print(f"  Tanker loads saved    : {result['tanker_loads_saved']} (5,000 L each)")
    print("\nSame 120 m2 roof across cities:")
    for city in CITY_MONSOON_MM:
        r = analyse(120, city, "concrete", 5)
        print(f"  {city:<10} {r['rainfall_mm']:>5} mm -> {r['total_litres']:>8,} litres")
    print("\nRoof material matters (Sagwara, 120 m2):")
    for roof in ROOF_RUNOFF:
        litres = round(harvest_litres(120, CITY_MONSOON_MM["Sagwara"], roof))
        print(f"  {roof:<12} runoff {ROOF_RUNOFF[roof]:.2f} -> {litres:,} litres")


if __name__ == "__main__":
    main()
