# GGEEBOOD FK-XBJ workshop measurements

The [six paired views](comparison.png) show the empty router at one depth setting. The four upright comparisons rotate the photographs by 180° on the page. Perspective, cropping and scale differ between the photographs. Use the model for external reference.

| Surface | Owner reading | How it enters the model |
| --- | ---: | --- |
| Overall height | 171 mm | From the work surface to the empty slide, at the photographed setting |
| Yellow shoe | 75 mm | Across the outside side panels, perpendicular to the rails |
| Black pad | Ø 75.5 mm | Across opposite padded faces, excluding the projecting clamp |
| Clear plate | 82.5 × 88 mm | The longer side appears transverse when the clamp faces the viewer |

## Reconstructing the proportions

The [sole view](PXL_20261221_140754013.jpg) is the best source for the plan. At 720 × 405 pixels the plate spans about 248 × 274 pixels. With the clamp at the right, the opening is roughly 17 pixels behind the centre in that view. Scaling along each plate axis independently gives a rearward offset of about 5.5 mm, an opening around 33 mm and screw pitches near 70 × 64 mm. Check those on the actual plate before making a template.

In the [speed-side photograph](PXL_20261221_140745999.jpg) the pad starts about one third of the way up and ends around three fifths. The metal barrel under it is hidden. Its nominal 65 mm model diameter is a visual estimate. The [top photograph](PXL_20261221_140758341.jpg) supplied the stepped entry and four contact positions. The visible contact block, slide lips, depth marks and spindle recess illustrate the profile only.

## Why the workshop photos take priority

The nameplate reads **GGEEBOOD**. The existing OOMP path retains `geebood` for compatibility. Searching both spellings, `FK-XBJ` and `cordless palm router DeWalt 18V transparent base` turned up several variants.

- The [UK Tool Store product image](https://m.media-amazon.com/images/I/41gT8zbNHYL._SL500_.jpg) shows a similar square sole, a different clamp and light-coloured controls.
- The [ManoMano image](https://cdn.manomano.com/images/images_products/41665592/P/168697217_4.jpg) shows a circular sole and a dust port. Its proportions would change the base outline.
- [Rontaly](https://own4less.co.uk/product/394209/rontaly-fk-xbj-18v-cordless-brushless-14-inch-trim-router-body-only) and [Mawiron](https://www.skelbiu.lt/skelbimai/nauja-akumuliatorine-medienos-freza-mawiron-88841232.html) listings use the same model code. Neither establishes this unit’s collet size.

The [worksheet](measurement.svg) leaves unmeasured dimensions blank. Edit the [source definition](../../config/part_details/tool_router_trim_18_volt_dewalt_xr_geebood_fk_xbj/working.yaml) when those readings are available. Rebuild with `python action_make_all.py --filter fk_xbj --render-blender`.
