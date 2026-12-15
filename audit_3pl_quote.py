"""Audit 3PL fulfillment quotes and warehouse exit costs from JSON or CSV."""
import argparse, json, sys

def audit_quote(data: dict) -> dict:
    orders = float(data.get("monthly_orders", 0))
    pick_pack = float(data.get("pick_pack_per_order", 0))
    extra_pick = float(data.get("extra_item_fee", 0)) * max(0.0, float(data.get("avg_units_per_order", 1)) - 1.0)
    pallets = float(data.get("pallets_stored", 0))
    pallet_rate = float(data.get("storage_per_pallet", 0))
    shipping = float(data.get("avg_shipping_per_order", 0))
    monthly_min = float(data.get("monthly_minimum", 0))
    onboarding = float(data.get("onboarding_fee", 0))
    exit_per_pallet = float(data.get("exit_handling_per_pallet", 35.0))

    fulfillment_monthly = max(monthly_min, orders * (pick_pack + extra_pick) + pallets * pallet_rate)
    shipping_monthly = orders * shipping
    total_monthly = round(fulfillment_monthly + shipping_monthly, 2)
    per_order = round(total_monthly / orders, 2) if orders > 0 else 0.0
    est_exit_cost = round(pallets * exit_per_pallet + onboarding, 2)
    return {
        "monthly_fulfillment_usd": round(fulfillment_monthly, 2),
        "monthly_shipping_usd": round(shipping_monthly, 2),
        "total_monthly_usd": total_monthly,
        "all_in_cost_per_order_usd": per_order,
        "estimated_switch_exit_cost_usd": est_exit_cost,
    }

def main():
    p = argparse.ArgumentParser(description="Audit 3PL fulfillment and switching costs.")
    p.add_argument("input_json", help="Path to JSON file with 3PL quote parameters")
    args = p.parse_args()
    with open(args.input_json, encoding="utf-8") as f:
        result = audit_quote(json.load(f))
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
