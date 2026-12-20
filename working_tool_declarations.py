"""Editable tool identities, reference dimensions and sourcing evidence."""


def get_tools(**kwargs):
    tools = []
    tools.append({
        "key": "tool_measure_caliper_digital_150_mm_length_mitutoyo_mit500_196_30",
        "taxonomy_1": "tool",
        "taxonomy_2": "measure",
        "taxonomy_3": "caliper",
        "taxonomy_4": "digital",
        "taxonomy_5": "150_mm_length",
        "taxonomy_14": "mitutoyo",
        "taxonomy_15": "mit500_196_30",
        "title": "Mitutoyo 500-196-30 digital caliper, 150 mm",
        "legacy_id": "tool_measure_caliper_digital_150_mm_length_mitutoyo_mit500_196_30",
        "model_kind": "caliper",
        "parameters": {
            "overall_length_mm": 233,
            "beam_width_mm": 16,
            "outside_jaw_mm": 40,
        },
        "model_note": "Closed caliper. Overall length, beam width and outside jaw length follow the Mitutoyo dimensional drawing. Slider, jaws and display are simplified for identification.",
        "sources": [
            {
                "title": "Mitutoyo AOS dimensional catalogue",
                "url": "https://www.mitutoyo.com/webfoo/wp-content/uploads/2129-AOS-Calipers.pdf",
                "supports": "Model identity, range and dimensional drawing.",
                "file": "mitutoyo_aos.pdf",
            },
        ],
    })
    tools.append({
        "key": "picquic_teeny_turner",
        "taxonomy_1": "tool",
        "taxonomy_2": "screw_driver",
        "taxonomy_3": "multi_driver",
        "taxonomy_5": "precision_size",
        "taxonomy_7": "teeny_turner_model",
        "taxonomy_14": "picquic",
        "title": "Picquic Teeny Turner precision multi-driver",
        "legacy_id": "tool_screw_driver_multi_driver_precision_size_teeny_turner_model_picquic",
        "model_kind": "stepped_body",
        "parameters": {
            "diameters_mm": [5.4, 7.5, 9, 28],
            "lengths_mm": [17, 4, 7, 41.5],
        },
        "model_note": "Four coaxial sections follow the archived OOMP drawing, read at its document scale. The handle and exposed bit use simplified round sections.",
        "sources": [
            {
                "title": "Picquic Teeny Turner",
                "url": "https://picquic.ca/teeny-turner/",
                "supports": "Product identification and supplied bits.",
            },
        ],
    })
    tools.append({
        "key": "tool_screwdriver_hex_m1d5_wera_60_mm",
        "taxonomy_1": "tool",
        "taxonomy_2": "screw_driver",
        "taxonomy_3": "precision",
        "taxonomy_4": "kraftform_micro_style",
        "taxonomy_5": "18_mm_diameter_157_mm_depth",
        "taxonomy_7": "hex_head_1_5_mm",
        "taxonomy_14": "wera",
        "taxonomy_15": "2054_series_05118066001",
        "title": "Tall precision hex screwdriver, 1.5 × 60 mm",
        "legacy_id": "tool_screw_driver_precision_kraftform_micro_style_18_mm_diameter_157_mm_depth_hex_head_1_5_mm_wera_2054_series_05118066001",
        "model_kind": "wera",
        "parameters": {
            "shaft_diameter_mm": 3,
            "shaft_length_mm": 60,
            "handle_length_mm": 97,
            "handle_diameter_mm": 18,
            "across_flats_mm": 1.5,
        },
        "model_note": "Wera specifies the shaft diameter, shaft length and handle length. The archived OOMP record supplies the 18 mm handle envelope. Grip taper, cap and tip transition are illustrative.",
        "sources": [
            {
                "title": "Wera 2054 Micro datasheet",
                "url": "https://hybris-media.wera.de/download/pdfgenerator-datasheets/en/05118066001.pdf",
                "supports": "Article number, hex size, blade diameter and lengths.",
                "file": "wera_05118066001.pdf",
                "image": "wera_05118066001.jpg",
            },
        ],
    })
    tools.append({
        "key": "tool_screwdriver_hex_m2_wera_60_mm",
        "taxonomy_1": "tool",
        "taxonomy_2": "screw_driver",
        "taxonomy_3": "precision",
        "taxonomy_4": "kraftform_micro_style",
        "taxonomy_5": "18_mm_diameter_157_mm_depth",
        "taxonomy_7": "hex_head_2_mm",
        "taxonomy_14": "wera",
        "taxonomy_15": "2054_series_05118068001",
        "title": "Tall precision hex screwdriver, 2 × 60 mm",
        "legacy_id": "tool_screw_driver_precision_kraftform_micro_style_18_mm_diameter_157_mm_depth_hex_head_2_mm_wera_2054_series_05118068001",
        "model_kind": "wera",
        "parameters": {
            "shaft_diameter_mm": 3,
            "shaft_length_mm": 60,
            "handle_length_mm": 97,
            "handle_diameter_mm": 18,
            "across_flats_mm": 2,
        },
        "model_note": "Wera specifies the shaft diameter, shaft length and handle length. The archived OOMP record supplies the 18 mm handle envelope. Grip taper, cap and tip transition are illustrative.",
        "sources": [
            {
                "title": "Wera 2054 Micro datasheet",
                "url": "https://hybris-media.wera.de/download/pdfgenerator-datasheets/en/05118068001.pdf",
                "supports": "Article number, hex size, blade diameter and lengths.",
                "file": "wera_05118068001.pdf",
                "image": "wera_05118068001.jpg",
            },
        ],
    })
    tools.append({
        "key": "tool_screwdriver_hex_m2d5_wera_60_mm",
        "taxonomy_1": "tool",
        "taxonomy_2": "screw_driver",
        "taxonomy_3": "precision",
        "taxonomy_4": "kraftform_micro_style",
        "taxonomy_5": "18_mm_diameter_157_mm_depth",
        "taxonomy_7": "hex_head_2_5_mm",
        "taxonomy_14": "wera",
        "taxonomy_15": "2054_series_05118070001",
        "title": "Tall precision hex screwdriver, 2.5 × 60 mm",
        "legacy_id": "tool_screw_driver_precision_kraftform_micro_style_18_mm_diameter_157_mm_depth_hex_head_2_5_mm_wera_2054_series_05118070001",
        "model_kind": "wera",
        "parameters": {
            "shaft_diameter_mm": 4,
            "shaft_length_mm": 60,
            "handle_length_mm": 97,
            "handle_diameter_mm": 18,
            "across_flats_mm": 2.5,
        },
        "model_note": "Wera specifies the shaft diameter, shaft length and handle length. The archived OOMP record supplies the 18 mm handle envelope. Grip taper, cap and tip transition are illustrative.",
        "sources": [
            {
                "title": "Wera 2054 Micro datasheet",
                "url": "https://hybris-media.wera.de/download/pdfgenerator-datasheets/en/05118070001.pdf",
                "supports": "Article number, hex size, blade diameter and lengths.",
                "file": "wera_05118070001.pdf",
                "image": "wera_05118070001.jpg",
            },
        ],
    })
    tools.append({
        "key": "tool_timer_80_mm_diameter_30_mm_depth_black",
        "taxonomy_1": "tool",
        "taxonomy_2": "timer",
        "taxonomy_5": "80_mm_diameter_30_mm_depth",
        "taxonomy_6": "black",
        "title": "Round black timer, 80 × 30 mm",
        "legacy_id": "tool_timer_80_mm_diameter_30_mm_depth_black",
        "model_kind": "timer_disc",
        "parameters": {
            "diameter_mm": 80,
            "depth_mm": 30,
        },
        "model_note": "External body envelope from the OOMP timer record. The holder has clearance around both faces and the rim.",
    })
    tools.append({
        "key": "tool_knife_utility_blade_disposal_can_olfa_dc_3",
        "taxonomy_1": "tool",
        "taxonomy_2": "knife",
        "taxonomy_3": "utility",
        "taxonomy_4": "blade_disposal_can",
        "taxonomy_14": "olfa",
        "taxonomy_15": "dc_3",
        "title": "OLFA DC-3 blade disposal can",
        "legacy_id": "tool_knife_utility_blade_disposal_can_olfa_dc_3",
        "model_kind": "olfa_can",
        "parameters": {
            "diameter_mm": 67,
            "depth_mm": 24,
        },
        "model_note": "Round yellow body and red face approximation using OLFA's overall length and thickness and product photograph. The sliding door, lettering and rim details are omitted.",
        "sources": [
            {
                "title": "OLFA Corporation DC-3 dimensions",
                "url": "https://www.olfa.co.jp/en/products/504.html",
                "supports": "Overall length of 67 mm and thickness of 24 mm.",
            },
            {
                "title": "OLFA DC-3 product page",
                "url": "https://olfa.com/products/dc-3-pocket-size-blade-disposal-can",
                "supports": "Identifies the pocket disposal can and OLFA article 1056984.",
            },
            {
                "title": "OLFA product photograph",
                "url": "https://olfa.com/cdn/shop/products/2e875173077f4421b16fb9e034db3cad.800.jpg?v=1629300618",
                "supports": "Manufacturer photograph of the DC-3.",
                "file": "olfa_dc3.jpg",
            },
        ],
    })
    tools.append({
        "key": "tool_measure_tape_measure_5000_mm_length_stanley_1_30_696",
        "taxonomy_1": "tool",
        "taxonomy_2": "measure",
        "taxonomy_3": "tape_measure",
        "taxonomy_5": "5000_mm_length",
        "taxonomy_14": "stanley",
        "taxonomy_15": "1_30_696",
        "title": "Stanley 1-30-696 tape measure, 5 m",
        "model_kind": "tape_measure",
        "parameters": {
            "width_mm": 69,
            "height_mm": 72,
            "depth_mm": 40,
            "corner_mm": 12,
            "face_depth_mm": 0.6,
        },
        "model_note": "Retracted Stanley Tylon 1-30-696, modelled with a 69 × 72 × 40 mm case from a distributor listing. The outline and coloured face follow the manufacturer photograph. The lock, hook and belt clip are simplified or omitted; dimensions and physical fit require confirmation on the actual tool.",
        "sources": [
            {
                "title": "Stanley Tylon 1-30-696",
                "url": "https://www.stanleytools.co.uk/en-gb/product/1-30-696/tylon-16-ft5m-19mm-wide-tape-measure-12-pk",
                "file": "stanley_1-30-696.jpg",
                "supports": "Product identity, 5 m tape, 19 mm blade and case photograph.",
            },
            {
                "title": "Arcmaster Tylon 1-30-696 dimensions",
                "url": "https://arcmaster.uk.com/product/stanley-tylon-pocket-tape-measure-5m-16ft/",
                "supports": "Distributor lists 69 mm width, 72 mm height and 40 mm depth.",
            },
            {
                "title": "L&S 1-30-696 size",
                "url": "https://www.lsengineers.co.uk/pocket-tape-5m-16ft-width-19mm-loose-by-stanley-1-30-696.html",
                "supports": "Independent distributor lists approximately 70 × 41 × 71 mm.",
            },
        ],
        "legacy_id": "tool_measure_tape_measure_5000_mm_length_stanley_1_30_696",
    })
    tools.append({
        "key": "tool_knife_utility_17_mm_blade",
        "taxonomy_1": "tool",
        "taxonomy_2": "knife",
        "taxonomy_3": "utility",
        "taxonomy_5": "17_mm_blade",
        "title": "Utility knife, 17 mm blade",
        "legacy_id": "tool_knife_utility_17_mm_blade",
    })
    tools.append({
        "key": "tool_knife_exacto_17mm_black",
        "taxonomy_1": "tool",
        "taxonomy_2": "knife",
        "taxonomy_3": "craft",
        "taxonomy_5": "17_mm",
        "taxonomy_6": "black",
        "taxonomy_7": "exacto_style",
        "model_kind": "photo_reference",
        "model_note": "Closed exterior based on the photo and a provisional 165 mm STANLEY 0-10-151 reference. The 17 mm OOMP label is retained. Size variant awaits measurement.",
        "parameters": {
            "recipe": "knife",
            "photo": "PXL_20261119_134702730.jpg",
            "trace_divisor": 8,
            "reference_length_mm": 165,
            "scale_path_px": [[112.5,60],[142.7,409.7]],
            "axis_px": [0.045,1],
        },
        "title": "Closed utility knife, 17 mm",
        "note": "Exacto is the holder project's spelling. The source gives no manufacturer article number.",
    })
    tools.append({
        "key": "tool_tdpb_drill_cleaner_m3",
        "taxonomy_1": "tool",
        "taxonomy_2": "drill_cleaner",
        "taxonomy_5": "m3",
        "taxonomy_7": "tdpb",
        "title": "TDPB M3 drill cleaner",
    })
    tools.append({
        "key": "tool_tdpb_drill_cleaner_m6",
        "taxonomy_1": "tool",
        "taxonomy_2": "drill_cleaner",
        "taxonomy_5": "m6",
        "taxonomy_7": "tdpb",
        "title": "TDPB M6 drill cleaner",
    })
    tools.append({
        "key": "tool_tdpb_nozzle_changer",
        "taxonomy_1": "tool",
        "taxonomy_2": "nozzle_changer",
        "taxonomy_7": "tdpb",
        "title": "TDPB nozzle changer",
    })
    tools.append({
        "key": "tool_screwdriver_driver_bit",
        "taxonomy_1": "tool",
        "taxonomy_2": "screwdriver",
        "taxonomy_3": "bit",
        "taxonomy_5": "60_mm_profile",
        "title": "Driver bit, 60 mm profile",
        "model_kind": "double_ended_bit",
        "parameters": {
            "length_mm": 60,
            "across_flats_mm": 6.35,
            "tip_length_mm": 8,
            "tip_diameter_mm": 3.2,
        },
        "model_note": "Representative 60 mm quarter-inch double-ended PH2/PZ2 bit. Length and drive size follow the HiKOKI product. The tapered hexagonal tips are simplified and their length and end diameter are estimates.",
        "sources": [
            {
                "title": "HiKOKI 60 mm double-ended PH/PZ bits",
                "url": "https://hikoki-powertools.eu/uk/en/machines-accessories/3-bits-1-4-double-ended-phillips-pozidrive-ph1-pz1-ph2-pz2-ph3-pz3-60mm/",
                "supports": "Overall length, quarter-inch drive and PH2/PZ2 ends.",
            },
        ],
    })
    tools.append({
        "key": "quarter_inch",
        "taxonomy_1": "tool",
        "taxonomy_2": "screwdriver",
        "taxonomy_3": "bit",
        "taxonomy_5": "quarter_inch_drive",
        "title": "Quarter-inch drive bit",
        "model_kind": "long_driver_bit",
        "parameters": {
            "length_mm": 89,
            "across_flats_mm": 6.35,
            "tip_length_mm": 8,
            "tip_diameter_mm": 3.2,
        },
        "model_note": "Representative Wera 851/4 Z PH2 bit, 89 mm long with a quarter-inch drive. The tapered tip is simplified and its length and end diameter are estimated.",
        "sources": [
            {
                "title": "Wera 851/4 Z PH2 datasheet",
                "url": "https://hybris-media.wera.de/download/pdfgenerator-datasheets/en/05059775001.pdf",
                "file": "wera_05059775001.pdf",
                "supports": "89 mm length, PH2 tip and quarter-inch drive.",
            },
        ],
    })
    tools.append({
        "key": "tool_screwdriver_multi_quikpik_200_mm_knife",
        "taxonomy_1": "tool",
        "taxonomy_2": "screw_driver",
        "taxonomy_3": "multi_driver",
        "taxonomy_5": "200_mm",
        "taxonomy_7": "quikpik",
        "title": "Quikpik multi-driver, 200 mm",
        "model_kind": "picquic_sixpac",
        "parameters": {
            "overall_length_mm": 200,
            "handle_diameter_mm": 32,
            "exposed_bit_length_mm": 57,
            "bit_across_flats_mm": 6.35,
            "shank_diameter_mm": 10,
            "shank_length_mm": 30,
            "bolster_across_flats_mm": 11.1125,
            "bolster_length_mm": 17,
        },
        "model_note": "Representative Picquic SIXPAC Plus, 200 mm overall and 32 mm handle diameter from a distributor listing. Picquic specifies 3-inch quarter-inch bits and a 7/16-inch hex bolster. Exposed bit, shank and bolster lengths are estimates for the stored-bit pose. The handle contour, stored bits and workshop specimen have not been measured.",
        "sources": [
            {
                "title": "Picquic SIXPAC Plus",
                "url": "https://picquic.ca/sixpac-plus/",
                "supports": "Manufacturer identifies three-inch quarter-inch bits and a 7/16-inch hex bolster.",
            },
            {
                "title": "Picquic SIXPAC Plus dimensions",
                "url": "https://www.harrant.cz/zbozi/picquic-sroubovak-s-vymennymi-bity-sixpac-plus-2/?parameterValueId=3122",
                "supports": "Distributor lists 200 mm overall length, 32 mm diameter and 76.2 mm bits.",
            },
            {
                "title": "Picquic SIXPAC Plus product photograph",
                "url": "https://hardwickandsons.com/products/picquic-sixpac-plus-multi-bit-screwdriver",
                "file": "picquic_sixpac_black.jpg",
                "supports": "Reference view of handle, shank and bit storage.",
            },
        ],
    })
    tools.append({
        "key": "tool_tdpb_glue_stick_prit_medium",
        "taxonomy_1": "stationery",
        "taxonomy_2": "glue_stick",
        "taxonomy_5": "medium",
        "taxonomy_7": "prit_style",
        "title": "Medium Prit glue stick",
        "model_kind": "pritt_stick",
        "parameters": {
            "diameter_mm": 26,
            "length_mm": 95,
            "base_length_mm": 6,
            "cap_length_mm": 28,
        },
        "model_note": "Representative PLUS Pritt medium NS-702, approximately 20 g and 26 × 95 mm. The red closed body and dark twist base are simplified, with estimated cap and base lengths. The workshop specimen has not been measured.",
        "sources": [
            {
                "title": "PLUS Pritt medium NS-702",
                "url": "https://itemplus.plus.co.jp/catalog/DispDetail.do?itemID=t000100000385&volumeName=00016",
                "supports": "Manufacturer lists medium, approximately 20 g, 26 mm diameter and 95 mm overall height.",
            },
        ],
    })
    tools.append({
        "key": "tool_marker_bic_clear_lid",
        "taxonomy_1": "stationery",
        "taxonomy_2": "felt_tip_pen",
        "taxonomy_7": "clear_lid",
        "taxonomy_14": "bic",
        "title": "BIC clear-lid marker",
    })
    tools.append({
        "key": "tool_marker_german_big",
        "taxonomy_1": "stationery",
        "taxonomy_2": "felt_tip_pen",
        "taxonomy_5": "large",
        "taxonomy_7": "german_style",
        "title": "Large German marker",
    })
    tools.append({
        "key": "tool_marker_ikea_mala",
        "taxonomy_1": "stationery",
        "taxonomy_2": "felt_tip_pen",
        "taxonomy_7": "mala",
        "taxonomy_14": "ikea",
        "title": "IKEA MÅLA marker",
        "sources": [
            {
                "title": "IKEA MÅLA felt-tip pens",
                "url": "https://www.ikea.com/gb/en/p/mala-felt-tip-pen-mixed-colours-20184041/",
                "supports": "Product-family reference. The holder record leaves the pack and colour unspecified.",
            },
        ],
    })
    tools.append({
        "key": "tool_marker_patterned_thicker",
        "taxonomy_1": "stationery",
        "taxonomy_2": "felt_tip_pen",
        "taxonomy_5": "thick",
        "taxonomy_7": "patterned",
        "title": "Thick patterned marker",
    })
    tools.append({
        "key": "sharpie_style_13mm",
        "taxonomy_1": "stationery",
        "taxonomy_2": "felt_tip_pen",
        "taxonomy_5": "13_mm_diameter_137_mm_length",
        "taxonomy_7": "sharpie_style",
        "title": "Sharpie-style felt-tip pen, 13 × 137 mm",
        "model_kind": "marker",
        "parameters": {
            "diameter_mm": 13,
            "length_mm": 137,
        },
        "model_note": "Nominal capped body from the vertical holder's tool identity. The 14 mm pocket includes clearance. Cap and barrel split are illustrative.",
    })
    tools.append({
        "key": "tool_pliers_needlenose_generic_130_mm_blue",
        "taxonomy_1": "tool",
        "taxonomy_2": "pliers",
        "taxonomy_3": "needle_nose",
        "taxonomy_5": "130_mm_length",
        "taxonomy_6": "blue",
        "model_kind": "photo_reference",
        "model_note": "Open-pose photo trace with a provisional 130 mm closed-length reference (Rapid PC-022). Jaw and grip depths are estimated.",
        "parameters": {
            "recipe": "pliers",
            "photo": "PXL_20261119_134632442.jpg",
            "trace_divisor": 8,
            "reference_length_mm": 130,
            "scale_path_px": [[174,78],[147.7,166.8],[54.5,349.5]],
            "axis_px": [0.02,1],
        },
        "title": "Blue needle-nose pliers, 130 mm",
    })
    tools.append({
        "key": "tool_side_cutters_generic_110_mm_red",
        "taxonomy_1": "tool",
        "taxonomy_2": "side_cutters",
        "taxonomy_5": "110_mm_length",
        "taxonomy_6": "red",
        "model_kind": "photo_reference",
        "model_note": "Open-pose photo trace with a provisional 110 mm closed-length reference (Rapid SA-706 RED). Grip thickness is estimated.",
        "parameters": {
            "recipe": "cutters",
            "photo": "PXL_20261119_134714181.jpg",
            "trace_divisor": 8,
            "reference_length_mm": 110,
            "scale_path_px": [[280.9,256.8],[287,215],[352.2,34.6]],
            "axis_px": [-0.03,-1],
        },
        "title": "Red side cutters, 110 mm",
    })
    tools.append({
        "key": "tool_wire_strippers_generic_120_red",
        "taxonomy_1": "tool",
        "taxonomy_2": "wire_strippers",
        "taxonomy_5": "120_mm_length",
        "taxonomy_6": "red",
        "model_kind": "photo_reference",
        "model_note": "Open-pose photo trace scaled to the candidate Anvil AV-LDWS catalogue length of 130 mm. The 120 mm OOMP label is retained. Thickness is estimated.",
        "parameters": {
            "recipe": "stripper",
            "photo": "PXL_20261119_134708286.jpg",
            "trace_divisor": 8,
            "reference_length_mm": 130,
            "scale_path_px": [[285,256],[275.8,212.6],[197.5,22.5]],
            "axis_px": [0.08,-1],
        },
        "title": "Red wire strippers, 120 mm",
    })
    tools.append({
        "key": "tool_marker_sharpie",
        "taxonomy_1": "stationery",
        "taxonomy_2": "felt_tip_pen",
        "taxonomy_3": "sharpie_standard_tip_style",
        "taxonomy_5": "13_mm_diameter_137_mm_length",
        "taxonomy_14": "sharpie",
        "title": "Sharpie standard-tip marker, 13 × 137 mm",
        "legacy_id": "stationery_felt_tip_pen_sharpie_standard_tip_style_13_mm_diameter_137_mm_length_sharpie",
        "model_kind": "marker",
        "parameters": {
            "diameter_mm": 13,
            "length_mm": 137,
        },
        "model_note": "The standard-tip OOMP record matches the branded v4 profile in diameter and length. Cap and barrel split are illustrative.",
    })
    tools.append({
        "key": "tool_wrench_m7",
        "taxonomy_1": "tool",
        "taxonomy_2": "wrench",
        "taxonomy_5": "m7",
        "title": "M7 spanner",
        "model_kind": "open_spanner",
        "parameters": {
            "across_flats_mm": 7,
            "length_mm": 80,
            "head_width_mm": 15,
            "thickness_mm": 2.7,
            "shank_width_mm": 6,
        },
        "model_note": "Generic 7 mm open-end spanner using the FACOM 34.7 as a dimensional reference. Length, maximum head width and thickness follow the catalogue. The square-on jaws and shank are simplified, and the workshop specimen has not been measured.",
        "sources": [
            {
                "title": "FACOM 34 metric open-end spanners",
                "url": "https://facom.eu/products/34-midget-double-open-end-wrenches-metric",
                "supports": "34.7 nominal jaw size, overall length, head width and thickness.",
            },
        ],
    })
    tools.append({
        "key": "tool_wrench_m8",
        "taxonomy_1": "tool",
        "taxonomy_2": "wrench",
        "taxonomy_5": "m8",
        "title": "M8 spanner",
        "model_kind": "combination_spanner",
        "parameters": {
            "across_flats_mm": 8,
            "length_mm": 145,
            "ring_width_mm": 12.1,
            "jaw_width_mm": 17.5,
            "ring_thickness_mm": 7,
            "jaw_thickness_mm": 5,
        },
        "model_note": "Generic 8 mm combination spanner using Stahlwille OPEN BOX 14 article 40100808 as a dimensional reference. Length and both head widths and thicknesses follow the catalogue. The straight body, head outlines and ring offset are simplified. The workshop specimen has not been measured.",
        "sources": [
            {
                "title": "Stahlwille OPEN BOX 14 article 40100808",
                "url": "https://stahlwille.com/en_gb/products/detail/874570",
                "supports": "8 mm jaw, 145 mm length, 17.5 mm open head width, 12.1 mm ring width, and 5 mm and 7 mm head thicknesses.",
            },
            {
                "title": "FACOM 34 metric open-end spanners",
                "url": "https://facom.eu/products/34-midget-double-open-end-wrenches-metric",
                "supports": "Alternative FACOM 34.8 has an 18.5 mm head, wider than the 18 mm single-holder pocket.",
            },
        ],
    })
    tools.append({
        "key": "tool_wrench_m10",
        "taxonomy_1": "tool",
        "taxonomy_2": "wrench",
        "taxonomy_5": "m10",
        "title": "M10 spanner",
        "model_kind": "combination_spanner",
        "parameters": {
            "across_flats_mm": 10,
            "length_mm": 144,
            "ring_width_mm": 15.7,
            "jaw_width_mm": 22.9,
            "ring_thickness_mm": 6.5,
            "jaw_thickness_mm": 5.1,
        },
        "model_note": "Generic 10 mm combination spanner using the Bahco 111M-10 as a dimensional reference. Length and head widths and thicknesses follow the catalogue. The straight shank, jaw outline and six-point ring are simplified. The workshop specimen has not been measured.",
        "sources": [
            {
                "title": "Bahco 111M metric flat combination spanners",
                "url": "https://www.bahco.com/int_en/metric-flat-combination-wrenches-with-chrome-finish-pb_111m_.html",
                "supports": "111M-10 across-flats size, length, two head widths and two head thicknesses.",
            },
        ],
    })
    tools.append({
        "key": "tool_wrench_m13",
        "taxonomy_1": "tool",
        "taxonomy_2": "wrench",
        "taxonomy_5": "m13",
        "title": "M13 spanner",
        "model_kind": "combination_spanner",
        "parameters": {
            "across_flats_mm": 13,
            "length_mm": 169,
            "ring_width_mm": 19.7,
            "jaw_width_mm": 29.2,
            "ring_thickness_mm": 7.6,
            "jaw_thickness_mm": 5.8,
        },
        "model_note": "Generic 13 mm combination spanner using the Bahco 111M-13 as a dimensional reference. Length and head widths and thicknesses follow the catalogue. The straight shank, jaw outline and six-point ring are simplified. The workshop specimen has not been measured.",
        "sources": [
            {
                "title": "Bahco 111M metric flat combination spanners",
                "url": "https://www.bahco.com/int_en/metric-flat-combination-wrenches-with-chrome-finish-pb_111m_.html",
                "supports": "111M-13 across-flats size, length, two head widths and two head thicknesses.",
            },
        ],
    })
    tools.append({
        "key": "tool_wrench_m21",
        "taxonomy_1": "tool",
        "taxonomy_2": "wrench",
        "taxonomy_5": "m21",
        "title": "M21 spanner",
        "model_kind": "combination_spanner",
        "parameters": {
            "across_flats_mm": 21,
            "length_mm": 280,
            "ring_width_mm": 29.8,
            "jaw_width_mm": 43,
            "ring_thickness_mm": 13,
            "jaw_thickness_mm": 8.5,
        },
        "model_note": "Generic 21 mm combination spanner using Stahlwille OPEN BOX 14 article 40102121 as a dimensional reference. Length and both head widths and thicknesses follow the catalogue. The straight body, head outlines and ring offset are simplified. The workshop specimen has not been measured.",
        "sources": [
            {
                "title": "Stahlwille OPEN BOX 14 article 40102121",
                "url": "https://stahlwille.com/en_gb/products/detail/874650",
                "supports": "21 mm jaw, 280 mm length, 43 mm open head width, 29.8 mm ring width, and 8.5 mm and 13 mm head thicknesses.",
            },
        ],
    })
    tools.append({
        "key": "hex_key_1_5",
        "taxonomy_1": "tool",
        "taxonomy_2": "hex_key",
        "taxonomy_5": "1_5_mm",
        "title": "1.5 mm metric hex key",
        "model_kind": "hex_key",
        "parameters": {
            "across_flats_mm": 1.5,
            "long_arm_mm": 46,
            "short_arm_mm": 15,
        },
        "model_note": "The holder specifies the hex size. Arm lengths follow the Wiha 350 short series as a representative example. The holder source leaves the key manufacturer unspecified. The elbow is simplified.",
        "sources": [
            {
                "title": "Wiha 350 short hex key dimensions",
                "url": "https://digicat.wiha.com/int/en/tools/l-keys/wiha-individual-key/hexagon-socket/l-keys/01126",
                "supports": "Representative arm lengths by nominal hex size.",
            },
        ],
    })
    tools.append({
        "key": "hex_key_2",
        "taxonomy_1": "tool",
        "taxonomy_2": "hex_key",
        "taxonomy_5": "2_mm",
        "title": "2 mm metric hex key",
        "model_kind": "hex_key",
        "parameters": {
            "across_flats_mm": 2,
            "long_arm_mm": 51,
            "short_arm_mm": 18,
        },
        "model_note": "The holder specifies the hex size. Arm lengths follow the Wiha 350 short series as a representative example. The holder source leaves the key manufacturer unspecified. The elbow is simplified.",
        "sources": [
            {
                "title": "Wiha 350 short hex key dimensions",
                "url": "https://digicat.wiha.com/int/en/tools/l-keys/wiha-individual-key/hexagon-socket/l-keys/01126",
                "supports": "Representative arm lengths by nominal hex size.",
            },
        ],
    })
    tools.append({
        "key": "hex_key_2_5",
        "taxonomy_1": "tool",
        "taxonomy_2": "hex_key",
        "taxonomy_5": "2_5_mm",
        "title": "2.5 mm metric hex key",
        "model_kind": "hex_key",
        "parameters": {
            "across_flats_mm": 2.5,
            "long_arm_mm": 57,
            "short_arm_mm": 20,
        },
        "model_note": "The holder specifies the hex size. Arm lengths follow the Wiha 350 short series as a representative example. The holder source leaves the key manufacturer unspecified. The elbow is simplified.",
        "sources": [
            {
                "title": "Wiha 350 short hex key dimensions",
                "url": "https://digicat.wiha.com/int/en/tools/l-keys/wiha-individual-key/hexagon-socket/l-keys/01126",
                "supports": "Representative arm lengths by nominal hex size.",
            },
        ],
    })
    tools.append({
        "key": "hex_key_3",
        "taxonomy_1": "tool",
        "taxonomy_2": "hex_key",
        "taxonomy_5": "3_mm",
        "title": "3 mm metric hex key",
        "model_kind": "hex_key",
        "parameters": {
            "across_flats_mm": 3,
            "long_arm_mm": 64,
            "short_arm_mm": 23,
        },
        "model_note": "The holder specifies the hex size. Arm lengths follow the Wiha 350 short series as a representative example. The holder source leaves the key manufacturer unspecified. The elbow is simplified.",
        "sources": [
            {
                "title": "Wiha 350 short hex key dimensions",
                "url": "https://digicat.wiha.com/int/en/tools/l-keys/wiha-individual-key/hexagon-socket/l-keys/01126",
                "supports": "Representative arm lengths by nominal hex size.",
            },
        ],
    })
    tools.append({
        "key": "hex_key_4",
        "taxonomy_1": "tool",
        "taxonomy_2": "hex_key",
        "taxonomy_5": "4_mm",
        "title": "4 mm metric hex key",
        "model_kind": "hex_key",
        "parameters": {
            "across_flats_mm": 4,
            "long_arm_mm": 72,
            "short_arm_mm": 29,
        },
        "model_note": "The holder specifies the hex size. Arm lengths follow the Wiha 350 short series as a representative example. The holder source leaves the key manufacturer unspecified. The elbow is simplified.",
        "sources": [
            {
                "title": "Wiha 350 short hex key dimensions",
                "url": "https://digicat.wiha.com/int/en/tools/l-keys/wiha-individual-key/hexagon-socket/l-keys/01126",
                "supports": "Representative arm lengths by nominal hex size.",
            },
        ],
    })
    tools.append({
        "key": "hex_key_5",
        "taxonomy_1": "tool",
        "taxonomy_2": "hex_key",
        "taxonomy_5": "5_mm",
        "title": "5 mm metric hex key",
        "model_kind": "hex_key",
        "parameters": {
            "across_flats_mm": 5,
            "long_arm_mm": 83,
            "short_arm_mm": 33,
        },
        "model_note": "The holder specifies the hex size. Arm lengths follow the Wiha 350 short series as a representative example. The holder source leaves the key manufacturer unspecified. The elbow is simplified.",
        "sources": [
            {
                "title": "Wiha 350 short hex key dimensions",
                "url": "https://digicat.wiha.com/int/en/tools/l-keys/wiha-individual-key/hexagon-socket/l-keys/01126",
                "supports": "Representative arm lengths by nominal hex size.",
            },
        ],
    })
    tools.append(stanley_locking_pliers(**kwargs))
    tools.append(draper_stapler(**kwargs))
    return tools


def stanley_locking_pliers(**kwargs):
    dimensions = kwargs.get("locking_pliers_dimensions_mm", [75, 180, 22])
    material = kwargs.get("locking_pliers_material", "yellow")
    sources = []
    sources.append({
        "title": "Stanley FATMAX FMHT0-75467",
        "url": "https://www.stanleytools.co.uk/en-gb/product/fmht0-75467/180mm-straight-jaw-lock-grip-pliers",
        "supports": "Straight-jaw locking pliers, product number and 180 mm length.",
    })
    sources.append({
        "title": "Stanley",
        "url": "https://assets.stanleytools.co.uk/EMEA/PRODUCT/IMAGES/HIRES/WHITEBG/FMHT0-75467_1_1680.webp",
        "file": "stanley_fmht0_75467.webp",
        "part_file": "image.webp",
        "supports": "Manufacturer’s product photograph.",
    })
    return {
        "key": "tool_pliers_locking_stanley_fmht0_75467",
        "taxonomy_1": "tool",
        "taxonomy_2": "pliers",
        "taxonomy_3": "locking",
        "taxonomy_5": "180_mm_length",
        "taxonomy_7": "straight_jaw",
        "taxonomy_14": "stanley",
        "taxonomy_15": "fmht0_75467",
        "title": "Stanley FATMAX FMHT0-75467 straight-jaw locking pliers, 180 mm",
        "model_kind": "box",
        "parameters": {
            "dimensions_mm": dimensions,
            "material": material,
        },
        "model_note": (
            "The box uses the supplied width, length and thickness in X, Y and Z. "
            "Stanley specifies the 180 mm length. The jaws and handles are represented by their overall envelope."
        ),
        "sources": sources,
    }


def draper_stapler(**kwargs):
    dimensions = kwargs.get("stapler_dimensions_mm", [155, 100, 24])
    material = kwargs.get("stapler_material", "yellow")
    sources = []
    sources.append({
        "title": "Rapid Electronics",
        "url": "https://static.rapidonline.com/catalogueimages/product/91/70/s91-7069p01wl.jpg",
        "supports": "Product photograph of the Draper 8692 with its anvil fitted.",
        "file": "draper_8692.jpg",
    })
    distributors = []
    distributors.append({
        "name": "Rapid Electronics",
        "part_number": "91-7069",
        "url": "https://www.rapidonline.com/draper-8692-diy-series-staple-gun-tacker-complete-with-12mm-staples-91-7069",
        "source": "Rapid Electronics product listing",
    })
    return {
        "key": "tool_stapler_draper_8692",
        "taxonomy_1": "tool",
        "taxonomy_2": "stapler",
        "taxonomy_14": "draper",
        "taxonomy_15": "8692",
        "title": "Draper 8692 DIY Series stapler",
        "holder_required": False,
        "model_kind": "box",
        "parameters": {
            "dimensions_mm": dimensions,
            "material": material,
        },
        "model_note": "The box represents the user-supplied overall dimensions in X, Y and Z.",
        "note": (
            "Rapid describes a plastic-bodied tacker with a removable plastic anvil, supplied with "
            "100 staples. The listed staples have 6–8 mm legs and a 12 mm crown."
        ),
        "sources": sources,
        "distributors": distributors,
    }

