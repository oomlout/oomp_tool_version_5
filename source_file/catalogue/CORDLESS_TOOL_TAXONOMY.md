## How the fields work

| Level | Meaning |
| --- | --- |
| 1 | `tool` for every record in this group |
| 2 | Family such as `drill`, `impact_driver`, `router` or `battery` |
| 3 | Subtype such as `hammer`, `trim`, `pack` or `charger`. Leave blank for impact drivers. |
| 4 | `18_volt_dewalt_xr` for the tool bodies and single-voltage packs, `18_54_volt_dewalt_xr_flexvolt` for dual-voltage packs and `dewalt_xr` for the charger |
| 5 | Battery capacity at 18 V or charger current. For example, `1_3_amp_hour` means 1.3 Ah and `4_amp` means 4 A. |
| 7 | `powerstack` on the pouch-cell packs, including the 5 Ah DCBP518 that shares a rating with the DCB184 |
| 14 | Brand on the item, `dewalt` or provisionally `geebood` |
| 15 | Model in lowercase with underscores for punctuation. Keep the UK mains suffix on `dcb1104_gb`. |

The [v5 navigation rules](../BUILD.md) group the first four levels. The DCD778 and DCF787 retain their OOMP Messy IDs. The first occurrence of `dewalt` in these IDs identifies the interface. The second identifies the manufacturer.

## Sourcing and compatibility

Use `model_label` to match the item and `source_model` for a particular kit or retail code when available. The [DeWalt battery table](https://service.dewalt.co.uk/i/DEWALT/GLOBALBOM/GB/DCF887/10/Instruction_Manual/EN/DCF887_T1_10_T20_GB__XE_09_2023.pdf#page=4) covers the older packs and both FLEXVOLT ratings. The [UK charger](https://www.dewalt.co.uk/en-gb/product/dcb1104-gb/xr-4a-charger) lists 12 V and 18 V XR plus 54 V XR FLEXVOLT.

Search `battery_platforms` for supported platforms. The Geebood FK-XBJ uses `reported_battery_platforms` separately because the owner supplied the brand, model and battery fit. Check its nameplate, router subtype and slide rails before designing a holder.
