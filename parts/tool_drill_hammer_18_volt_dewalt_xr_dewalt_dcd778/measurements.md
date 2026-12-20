# DCD778 Type 2 · first model review

The first pass is useful for the overall size and for identifying the tool. It records the correct specimen and chuck position, preserves all seven photos and distinguishes the owner's measurements from two conflicting kit listings. The next pass should concentrate on **where the head changes section and where the grip meets the shoe**. The stock drill profile misses both landmarks.

See the [source research](research.md), [identity plate](PXL_20261220_172240156.jpg) and [measurement record](working.yaml). The numbers below describe the generic profile at review time. They do not change the CAD parameters.

## What passed

- The plate reads DCD778 Type 2. A kit suffix is still unconfirmed. Use 197 mm from the rear motor face to the open chuck nose, excluding jaw teeth. Keep 203 and 209 mm as catalogue references with unresolved datums.
- The rear cap spans 56.5 mm and the empty shoe spans 66.5 mm in the generated geometry. The owner measured across the motor housing without specifying a section. Confirm where the calipers touched before treating the rear cap as an exact match.
- The 72 components agree across both YAML stages. The STL is one watertight volume measuring 205 × 197 × 66.5 mm in CAD axis order. The GLB has 72 geometries and spans 0.205 × 0.0665 × 0.197 m. The 205 mm height is an inherited estimate.
- The A4 sheet identifies the head length as measured. The comparison keeps the branded side facing the same way as the photo. The five render views and clean line drawing make the remaining discrepancies visible.

## Where the housing changes colour

Use the rear face and metal nose as anchors. Pick the yellow-to-black junction at the front of the yellow body, before the large ribbed collar. Measure in full-frame previews, never in the independently fitted comparison boxes. For these nearly horizontal views the approximate distance from the rear is `197 × (joint_x − rear_x) / (nose_x − rear_x)`. The signs handle a left-facing tool.

| View | Preview, px | Rear / joint / nose x, px | Joint from rear |
| --- | --- | --- | --- |
| [Branded side](PXL_20261220_171808928.jpg) | 416 × 740 | 341 / 218 / 42 | ≈81 mm |
| [Plate side](PXL_20261220_172245308.jpg) | 1020 × 574 | 297 / 519 / 809 | ≈85 mm |
| [Top](PXL_20261220_172249160.jpg) | 1020 × 574 | 250 / 507 / 843 | ≈85 mm |

The photographs suggest a transition about 41–43% of the way along the head. The CAD transition is around 52%. Perspective, lens position, rounded shoulders and point selection limit precision. This is enough to flag the discrepancy for revision. The 81–85 mm spread is not a machining tolerance.

The generic recipe ends the motor at Y = 89 mm, then adds a **yellow** gear case up to Y = 103 mm. Its black collar starts at Y = 102 mm. Moving only `motor_end_mm` will leave the visible joint in the wrong place. Give the end of the yellow shell, black gear case, ribbed collar and chuck their own stations. Compare the new visible edge with all three references.

## Next changes, in priority order

| Area | What the photos show and how to check the next pass |
| --- | --- |
| Shoe and grip | On the two side previews the heel lies around x = 309 and 370, suggesting a setback around 21 and 28 mm. The CAD shoe starts just 10 mm ahead of the motor back. Confirm the heel and toe independently before moving the grip. The hand obscures part of it. Ask for a hands-free side view and the shoe length. |
| Head and controls | The [top view](PXL_20261220_172249160.jpg) shows a raised yellow surround and recessed black speed switch. The model has a smooth crown and a selector on the foot. Replace that inherited control. Add the numbered and fluted collar, textured chuck sleeve and stepped metal nose. Inspect the top and side again. |
| Front and nose | The [front](PXL_20261220_171819488.jpg) shows recessed jaws and a light above the trigger. The model shows a flat dot and misses the lamp. The metal nose ends at 196.8 mm. Only the cosmetic jaw marking reaches 197 mm. Check the metal face separately. The 13 mm chuck capacity does not establish the visible opening in this pose. |
| Heel and underside | The [underside](PXL_20261220_172252133.jpg) shows a cavity with yellow lips, a dark contact block and a projecting lug. The current foot is closed with the colour bands reversed. Model the visible recess and outline. Keep mating dimensions unverified until physically measured. |
| Back and sides | The [rear](PXL_20261220_171816191.jpg) shows two vents and a two-line badge. The two sides have different plates, louvres, inlays and clip fittings. Start with the DCF787 cap, shallow inlay and open-foot builders, then check each against the drill. Retain the drill's controller and nose arrangement. Omit private codes and unsupported markings. |

For the next review, report the before and after joint positions, heel and toe, drive-axis height, trigger clearance and actual metal nose endpoint. Ask for the height from the shoe underside to the crown and a straight side photo with a ruler in the tool plane. Keep hidden grip sections, rail engagement and holder fit provisional.
