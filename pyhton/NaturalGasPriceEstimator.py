import csv
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

# Step 1: Read and clean CSV
dates = []
prices = []

with open("Nat_Gas.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        date = datetime.strptime(row["Dates"], "%m/%d/%y")
        price = float(row["Prices"])
        dates.append(date)
        prices.append(price)

# Step 2: Interpolation function
def estimate_price(target_date):
    if target_date < dates[0]:
        raise ValueError("Date is before available data")
    
    if target_date <= dates[-1]:
        for i in range(len(dates)-1):
            if dates[i] <= target_date <= dates[i+1]:
                # Linear interpolation
                days_diff = (dates[i+1] - dates[i]).days
                fraction = (target_date - dates[i]).days / days_diff
                return prices[i] + fraction * (prices[i+1] - prices[i])
    
    # Step 3: Extrapolation (simple linear trend)
    months = [(d.year - dates[0].year)*12 + d.month - dates[0].month for d in dates]
    slope = (prices[-1] - prices[0]) / (months[-1] - months[0])
    extra_months = (target_date.year - dates[-1].year)*12 + target_date.month - dates[-1].month
    return prices[-1] + slope * extra_months

# Step 4: Create predictions for next 12 months
pred_dates = []
pred_prices = []
for i in range(1, 13):
    next_month = dates[-1] + timedelta(days=30*i)
    pred_dates.append(next_month)
    pred_prices.append(estimate_price(next_month))

# Step 5: Plot
plt.figure(figsize=(10,5))
plt.plot(dates, prices, label="Historical Prices", marker="o")
plt.plot(pred_dates, pred_prices, label="Predicted Prices", linestyle="--", marker="x")
plt.xlabel("Date")
plt.ylabel("Natural Gas Price")
plt.title("Natural Gas Price: Historical and 1-Year Forecast")
plt.legend()
plt.grid(True)
plt.show()

# Example usage:
user_input = "2024-11-15"
target_date = datetime.strptime(user_input, "%Y-%m-%d")
print(f"Estimated price on {user_input}: {estimate_price(target_date):.2f}")


from datetime import datetime, timedelta
from typing import Callable, List, Tuple, Dict

DateStr = str  # "YYYY-MM-DD"

def daterange(start_date, end_date):
    """Yield all dates from start_date to end_date inclusive."""
    cur = start_date
    while cur <= end_date:
        yield cur
        cur += timedelta(days=1)

def parse_date(d: DateStr) -> datetime:
    return datetime.strptime(d, "%Y-%m-%d")

def default_demo_price_fn(dt: datetime) -> float:
    """
    Simple stand-in price curve: linear trend + mild seasonality.
    Replace with your Task-1 estimator: estimate_price(pd.Timestamp(...))
    """
    t0 = datetime(2020, 10, 31)
    days = (dt - t0).days
    trend = 0.005 * (days / 30.0)  # ~0.5¢ per month
    import math
    season = 0.7 * math.sin(2 * math.pi * days / 365.0 + 0.8)
    base = 10.0
    return max(0.0, base + trend + season)

def price_storage_contract(
    injection_plan: List[Tuple[DateStr, float]],     # [(date, volume_to_inject)]
    withdrawal_plan: List[Tuple[DateStr, float]],    # [(date, volume_to_withdraw)]
    price_fn: Callable[[datetime], float],           # function(date)->price
    inj_rate_per_day: float,                         # max injectable on any one date
    wdr_rate_per_day: float,                         # max withdrawable on any one date
    max_volume: float,                               # tank/cavern capacity
    storage_cost_per_unit_per_day: float,            # carrying cost
    initial_inventory: float = 0.0,
    target_end_inventory: float = 0.0,
) -> Dict:
    """
    Simulates day-by-day inventory & cashflows.
    Assumptions: zero interest, no transport delay, ignore holidays/weekends.
    """
    # Build daily schedules
    inj_map: Dict[datetime, float] = {}
    wdr_map: Dict[datetime, float] = {}

    for d, v in injection_plan:
        dt = parse_date(d)
        inj_map[dt] = inj_map.get(dt, 0.0) + float(v)
    for d, v in withdrawal_plan:
        dt = parse_date(d)
        wdr_map[dt] = wdr_map.get(dt, 0.0) + float(v)

    if not inj_map and not wdr_map:
        raise ValueError("No injections or withdrawals provided.")

    start = min([*inj_map.keys(), *wdr_map.keys()])
    end = max([*inj_map.keys(), *wdr_map.keys()])

    inventory = float(initial_inventory)
    net_value = 0.0
    daily_records = []

    # Iterate each day, accrues storage cost, apply any scheduled flows
    for day in daterange(start, end):
        # storage carrying cost on the opening inventory for this day
        carry_cost = inventory * storage_cost_per_unit_per_day
        net_value -= carry_cost

        inj = inj_map.get(day, 0.0)
        wdr = wdr_map.get(day, 0.0)

        # Enforce daily rate caps
        if inj > inj_rate_per_day:
            raise ValueError(f"{day.date()}: Inject {inj} exceeds daily limit {inj_rate_per_day}.")
        if wdr > wdr_rate_per_day:
            raise ValueError(f"{day.date()}: Withdraw {wdr} exceeds daily limit {wdr_rate_per_day}.")

        # Apply injection first, then withdrawal (you can swap if your desk convention differs)
        px = price_fn(day)

        if inj > 0:
            if inventory + inj > max_volume:
                raise ValueError(f"{day.date()}: Capacity exceeded. Inventory {inventory} + inj {inj} > {max_volume}.")
            inventory += inj
            net_value -= inj * px  # cash outflow: buying gas

        if wdr > 0:
            if wdr > inventory:
                raise ValueError(f"{day.date()}: Not enough inventory to withdraw {wdr}. Current {inventory}.")
            inventory -= wdr
            net_value += wdr * px  # cash inflow: selling gas

        daily_records.append({
            "date": day.strftime("%Y-%m-%d"),
            "price": px,
            "injected": inj,
            "withdrawn": wdr,
            "carry_cost": carry_cost,
            "inventory_end": inventory,
            "net_value_to_date": net_value
        })

    # Optional: enforce end inventory target
    end_inventory_penalty = 0.0
    if abs(inventory - target_end_inventory) > 1e-9:
        # You can choose: raise, auto-liquidate, or penalize.
        # Here we auto-liquidate on the last day at last price (desk often models this).
        last_day = end
        last_px = price_fn(last_day)
        diff = inventory - target_end_inventory
        if diff > 0:
            # Sell excess inventory
            inventory -= diff
            net_value += diff * last_px
        else:
            # Buy to top-up
            needed = -diff
            # enforce that buy doesn't breach capacity (it won't, we're adding to meet target)
            inventory += needed
            net_value -= needed * last_px

        end_inventory_penalty = diff  # just report the amount forcibly liquidated
        daily_records.append({
            "date": last_day.strftime("%Y-%m-%d"),
            "price": last_px,
            "injected": (0.0 if diff >= 0 else -diff),
            "withdrawn": (diff if diff > 0 else 0.0),
            "carry_cost": 0.0,
            "inventory_end": inventory,
            "net_value_to_date": net_value,
            "note": "Auto-liquidation to meet target_end_inventory"
        })

    return {
        "contract_value": net_value,
        "final_inventory": inventory,
        "start_date": start.strftime("%Y-%m-%d"),
        "end_date": end.strftime("%Y-%m-%d"),
        "auto_liquidation_volume": end_inventory_penalty,
        "daily_ledger": daily_records,
    }

# -------------------------
# Quick TEST / DEMO SECTION
# -------------------------
if __name__ == "__main__":
    # Example plans (edit these or plug in user choices)
    injections = [
        ("2024-11-01", 50.0),
        ("2024-12-01", 50.0),
        ("2025-01-15", 30.0),
    ]
    withdrawals = [
        ("2025-02-01", 40.0),
        ("2025-03-01", 40.0),
        ("2025-04-01", 50.0),
    ]

    # Use your Task-1 price function here
    price_fn = default_demo_price_fn  # replace with your estimate_price wrapper

    result = price_storage_contract(
        injection_plan=injections,
        withdrawal_plan=withdrawals,
        price_fn=price_fn,
        inj_rate_per_day=60.0,
        wdr_rate_per_day=60.0,
        max_volume=120.0,
        storage_cost_per_unit_per_day=0.01,  # e.g., 1¢ per unit per day
        initial_inventory=0.0,
        target_end_inventory=0.0,
    )

    print("=== Storage Contract Result ===")
    print("Start:", result["start_date"], " End:", result["end_date"])
    print("Final Inventory:", result["final_inventory"])
    print("Auto-liquidation volume:", result["auto_liquidation_volume"])
    print("Contract Value (0% discounting):", round(result["contract_value"], 2))

    # Optional: peek at a few ledger lines
    for row in result["daily_ledger"][:5] + result["daily_ledger"][-5:]:
        print(row)
