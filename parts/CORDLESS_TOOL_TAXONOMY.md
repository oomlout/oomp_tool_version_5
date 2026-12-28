<!-- oomp-tools:start -->
# Cordless tools, batteries and chargers

[Tool catalogue](../README.md) · [Populate declarations](../config/part_details/)

Each tool body, removable battery and charger has its own OOMP record. Open a part for the exact model, taxonomy and source links.

## Tool bodies

| Part | Source model |
| --- | --- |
| [DeWalt DCD778 18 V XR combi drill](tool_drill_hammer_18_volt_dewalt_xr_dewalt_dcd778/README.md) | DCD778M2T-GB |
| [Ryobi R18PD3 18 V ONE+ percussion drill](tool_drill_hammer_18_volt_ryobi_one_plus_ryobi_r18pd3/README.md) | R18PD3-0 |
| [Ryobi R18GLU 18 V ONE+ cordless glue gun](tool_glue_gun_18_volt_ryobi_one_plus_ryobi_r18glu/README.md) | R18GLU-0 |
| [DeWalt DCF787 18 V XR impact driver](tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf787/README.md) | DCF787N-XJ |
| [DeWalt DCF85M 18 V XR McLaren impact driver](tool_impact_driver_18_volt_dewalt_xr_dewalt_dcf85m/README.md) | DCF85MM1T-GB |
| [GGEEBOOD FK-XBJ cordless trim router](tool_router_trim_18_volt_dewalt_xr_geebood_fk_xbj/README.md) | FK-XBJ |

## Battery packs

Packs are ordered by capacity at 18 V. Each FLEXVOLT row includes the rating at 54 V for the same pack.

[![DeWalt packs at a common scale](../output/pdf/battery_all.png)](../output/pdf/battery_all.pdf)

| Part | Source model |
| --- | --- |
| [DeWalt DCB185 XR battery, 1.3 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_1_3_amp_hour_dewalt_dcb185/README.md) | DCB185 |
| [Ryobi RB18L13 18 V ONE+ 1.3 Ah battery](tool_battery_pack_18_volt_ryobi_one_plus_1_3_amp_hour_ryobi_rb18l13/README.md) | RB18L13 |
| [DeWalt DCB181 XR battery, 1.5 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_1_5_amp_hour_dewalt_dcb181/README.md) | DCB181 |
| [DeWalt DCBP034 XR POWERSTACK battery, 1.7 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_1_7_amp_hour_powerstack_dewalt_dcbp034/README.md) | DCBP034-XJ |
| [DeWalt DCB183 XR battery, 2 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_2_amp_hour_dewalt_dcb183/README.md) | DCB183-XJ |
| [DeWalt DCB187 XR battery, 3 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_3_amp_hour_dewalt_dcb187/README.md) | DCB187 |
| [DeWalt DCBP318 XR POWERSTACK battery, 3.5 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_3_5_amp_hour_powerstack_dewalt_dcbp318/README.md) | DCBP318-XJ |
| [DeWalt DCB182 XR battery, 4 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_4_amp_hour_dewalt_dcb182/README.md) | DCB182-XJ |
| [DeWalt DCB184 XR battery, 5 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_dewalt_dcb184/README.md) | DCB184-XJ |
| [DeWalt DCBP518 XR POWERSTACK battery, 5 Ah at 18 V](tool_battery_pack_18_volt_dewalt_xr_5_amp_hour_powerstack_dewalt_dcbp518/README.md) | DCBP518-XJ |
| [Ryobi RB18L50 18 V ONE+ 5 Ah battery](tool_battery_pack_18_volt_ryobi_one_plus_5_amp_hour_ryobi_rb18l50/README.md) | RB18L50 |
| [DeWalt DCB546 XR FLEXVOLT battery, 6 Ah at 18 V / 2 Ah at 54 V](tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_6_amp_hour_dewalt_dcb546/README.md) | DCB546-XJ |
| [DeWalt DCB547 XR FLEXVOLT battery, 9 Ah at 18 V / 3 Ah at 54 V](tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_9_amp_hour_dewalt_dcb547/README.md) | DCB547-XJ |
| [DeWalt DCB548 XR FLEXVOLT battery, 12 Ah at 18 V / 4 Ah at 54 V](tool_battery_pack_18_54_volt_dewalt_xr_flexvolt_12_amp_hour_dewalt_dcb548/README.md) | DCB548-XJ |

## Chargers

| Part | Source model |
| --- | --- |
| [DeWalt DCB1104-GB XR 4 A UK charger](tool_battery_charger_dewalt_xr_4_amp_dewalt_dcb1104_gb/README.md) | DCB1104-GB |
<!-- oomp-tools:end -->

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
