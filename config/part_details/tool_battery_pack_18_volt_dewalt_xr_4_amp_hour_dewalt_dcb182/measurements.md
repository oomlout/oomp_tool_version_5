# DCB182 Type 2 | 4.0 Ah XR slide battery

The [underside plate](PXL_20261220_173854156.jpg) identifies this pack as a DeWalt DCB182 Type 2, 18 V, 4.0 Ah, 72 Wh. The arithmetic check is 18 × 4 = 72. The [UK listing](https://www.dewalt.co.uk/en-gb/product/dcb182-xj/18v-xr-4ah-battery) supplies the retail suffix -XJ and confirms the three-LED gauge. The visible plate takes priority for the model and revision. The full set of five originals accompanies [working.yaml](working.yaml).

## Choosing a provisional scale

| Source | Length | Width | Height | Mass | Height / length |
| --- | ---: | ---: | ---: | ---: | ---: |
| [DeWalt regional product data](https://asia.dewalt.global/product/dcb182-xj/18v-xr-4ah-battery) | 115 mm | 80 mm | 68 mm | 0.63 kg | 0.591 |
| [Farnell product sheet](https://www.farnell.com/datasheets/1746856.pdf#page=1) | 110 mm | — | 65 mm | 0.61 kg | 0.591 |
| [RS product sheet](https://docs.rs-online.com/c96a/0900766b814654a8.pdf#page=1) | 105 mm | — | 60 mm | — | 0.571 |
| [Workshop side view](PXL_20261220_173839500.jpg) | 473 px | — | 280 px | — | 0.592 |

Use the first row as a single published set. The first two sets have virtually identical proportions. A side photograph cannot choose between them. The sources do not establish which projections they include or whether they cover this exact mould. No physical readings were supplied. The model places the front of the paddle at X = 0, gauge rim at X = 115, outer ribs at Y = ±40, feet at Z = 0 and release crown at Z = 68 mm. These are modelling decisions. No fit tolerance has been established.

## What the photographs support

The following picks refer to the entire 4032 × 2268 image displayed at 896 × 504. Multiply a pick by 4.5 to recover original coordinates. The origin is the top left. Each camera has its own scale. The windows in the YAML only frame the comparison.

| Original | Observation and calculation | Model decision |
| --- | --- | --- |
| [Side, release at left](PXL_20261220_173839500.jpg) | X runs from 237 to 710. The base is at y 352, the crown at 72, the shoulder at 150 and the shell split near 212. (352 − 150) × 115 / 473 ≈ 49.1 mm. | Shoulder 49 mm, seam near 34 mm. The side panel starts its yellow artwork near x 372, about 33 mm from the release. Five ribs occupy the space ahead of it. |
| [Other side](PXL_20261220_173846459.jpg) | Release at right, grip ribs at right. Both badges read left to right. | Reverse the placement of the grip in the camera view. Draw the lettering separately on each face to keep it legible. |
| [Gauge](PXL_20261220_173843221.jpg) | The yellow panel spans about 136 of 306 body pixels. 80 × 136 / 306 ≈ 35.6 mm. Battery key on the left and three dark windows on the right. | 36 mm insert, separate bezel, icon, rule and three unlit indicators. |
| [Top](PXL_20261220_173849787.jpg) | Release at right. The five gaps centre near y 202, 228, 250, 272, 298. Case spans y 93–386. The flange and catch appear about 204 and 99 px wide. Their raw projections give about 56 and 27 mm. | Higher surfaces appear enlarged. Use provisional 52 and 24 mm widths, with symmetric slot centres at −12, −5.5, 0, 5.5 and 12 mm. The correction is a judgement call. The side image puts the latch near (397 − 237) × 115 / 473 ≈ 39 mm and the end of the terminal block near 93 mm. Model stations are 38 and 93 mm. |
| [Underside](PXL_20261220_173854156.jpg) | Four screw positions, transverse relief, several skid rows and a dark information panel. | Represent the bosses, feet and key ratings. The relief, fasteners and lettering are simplified. The actual plate is the record of Type and compliance markings. |

The top gives a projected width to length ratio of 293 / 449 ≈ 0.653, compared with 80 / 115 ≈ 0.696 in CAD. If treated as a flat scan this would imply about 75 mm width. Perspective and the different planes of the rails and case leave the width uncertain. Measure across the proudest ribs before using it for a pocket.

## External visual checks

- [DeWalt product photograph](https://assets.dewalt.co.uk/EMEA/PRODUCT/IMAGES/HIRES/WHITEBG/DCB182_1_1680.webp) shows the recessed yellow release and rising black surround. There is no straight-on release view in the supplied set. Paddle width (41 mm), slope and grooves are inferred. This product image has different badge coverage. The workshop ribbed case wins for the sides.
- [ManoMano listing](https://www.manomano.fr/p/dewalt-batterie-18v-4ah-li-ion-dcb182-xj-1301011) and [underside image](https://cdn.manomano.com/images/images_products/548199/L/8280145_3.jpg) give a second look at the Type 2 plate and bosses.
- [Altex listing](https://altex.ro/acumulator-original-dewalt-dcb182-18v-4-0ah-xr-li-ion/cpd/68C1B0808488D/) and [rear view](https://lcdn.altex.ro/media/catalog/product/6/8/68c1b0808488d_1_w818blo3_68c1b0809c345_8fd70611.jpg) corroborate the small ribbed catch, five openings and gauge layout. These sources are linked for visual checks. The comparison uses only the owner's files.

Useful searches included `"DCB182-XJ" battery "Width" DeWalt product width length height`, `DeWalt DCB182 4Ah XR 18V side front back gauge genuine battery DCB182-XJ` and `DeWalt DCB182 XR Akku Ladestandanzeige accu achterkant`. Search by bare code as well as retail suffix. Look at the mould details before borrowing any feature from another photograph.

## Next physical checks

1. Measure release to gauge including all projections, maximum width across ribs, overall height on a level surface, then height to the shoulder. Record both ends of each measurement.
2. Measure outside flange width and its height above the shoulder. Locate the latch from the release end and measure the tongue width and travel. Check the end of the terminal block and the underside recess independently.
3. Photograph the release square on with the pack at rest. Rerun the seven cameras after changing any model parameter and check both labels, the underside and the end clearances again.

This is an exterior reference for cataloguing and layout. It omits cell internals, pin functions, spring motion and mating tolerances. The comparison frames each view independently and cannot prove a mechanical fit.
