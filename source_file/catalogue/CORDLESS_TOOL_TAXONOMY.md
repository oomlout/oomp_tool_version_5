## How the fields work

| Level | Meaning |
| --- | --- |
| 1 | `tool` for every record in this group |
| 2 | Family such as `drill`, `impact_driver`, `router`, `glue_gun` or `battery` |
| 3 | Subtype such as `hammer`, `trim`, `pack` or `charger`. Leave blank for impact drivers and glue guns. |
| 4 | `18_volt_ryobi_one_plus` for ONE+ tools and post packs, `18_volt_dewalt_xr` for XR bodies and single-voltage packs, `18_54_volt_dewalt_xr_flexvolt` for dual-voltage packs and `dewalt_xr` for the charger |
| 5 | Battery capacity at 18 V or charger current. For example, `1_3_amp_hour` means 1.3 Ah and `4_amp` means 4 A. |
| 7 | `powerstack` on the pouch-cell packs, including the 5 Ah DCBP518 that shares a rating with the DCB184 |
| 14 | Brand key, `ryobi`, `dewalt` or the historical alias `geebood` |
| 15 | Model in lowercase with underscores for punctuation. Keep the UK mains suffix on `dcb1104_gb`. |

The [v5 navigation rules](../BUILD.md) group the first four levels. The DCD778 and DCF787 retain their OOMP Messy IDs. The first occurrence of `dewalt` in these IDs identifies the interface. The second identifies the manufacturer.

## Sourcing and compatibility

Use `model_label` to match the item and `source_model` for a particular kit or retail code when available. The [DeWalt battery table](https://service.dewalt.co.uk/i/DEWALT/GLOBALBOM/GB/DCF887/10/Instruction_Manual/EN/DCF887_T1_10_T20_GB__XE_09_2023.pdf#page=4) covers the older packs and both FLEXVOLT ratings. The [UK charger](https://www.dewalt.co.uk/en-gb/product/dcb1104-gb/xr-4a-charger) lists 12 V and 18 V XR plus 54 V XR FLEXVOLT.

Search `battery_platforms` for supported platforms. The GGEEBOOD FK-XBJ retains `geebood` as its catalogue alias. Its workshop nameplate confirms the brand and model. DeWalt XR compatibility remains in `reported_battery_platforms` because it comes from the owner. Check the slide rails before designing a holder.

For Ryobi ONE+, use the plate code for level 15. The two RB18L packs share a post shape and have different case heights. Keep a bare tool separate from its pack. The same nominal voltage does not establish physical compatibility across platforms.
