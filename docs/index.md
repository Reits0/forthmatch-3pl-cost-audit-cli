# ForthMatch 3PL Cost Audit CLI

`forthmatch-3pl-cost-audit-cli` is a lightweight open-source utility for ecommerce operators auditing third-party logistics (3PL) proposals and estimating warehouse switching costs before signing a contract.

## What it calculates

1. **Monthly fulfillment spend:** Pick-and-pack base fee, extra-unit pick fees, pallet storage, and monthly minimum floor enforcement.
2. **All-in cost per order:** Combined fulfillment + average outbound postage per shipped order.
3. **Estimated switching & exit exposure:** Outbound pallet handling fees plus new-warehouse onboarding fees.

## Sample JSON input

```json
{
  "monthly_orders": 2500,
  "pick_pack_per_order": 3.45,
  "extra_item_fee": 0.65,
  "avg_units_per_order": 1.8,
  "pallets_stored": 28,
  "storage_per_pallet": 26.0,
  "avg_shipping_per_order": 6.20,
  "monthly_minimum": 1000.0,
  "onboarding_fee": 750.0,
  "exit_handling_per_pallet": 35.0
}
```

## Run locally

```bash
python audit_3pl_quote.py sample_quote.json
```

## Interactive tools & benchmarks

- [ForthMatch](https://forthmatch.io) (ecommerce 3PL matching & benchmarks)
- [3PL Cost Calculator](https://forthmatch.io/tools/3pl-cost-calculator)
- [3PL Exit & Switching Cost Calculator](https://forthmatch.io/tools/3pl-exit-calculator)
- [Global 3PL Directory](https://forthmatch.io/3pl-directory)
