# Drawer labels

![Drawer labels](examples/01_small/preview.svg)
![Drawer labels](examples/02_large/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# label/drawer

Print a drawer label at 38.1 × 25.4 mm or 76.2 × 50.8 mm with BIP39 and MD5-6.

Avoid when more than three detail lines or a primary value that cannot be read at actual size.

## Source files relative to the project root

- [`helper/label/drawer/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example label/drawer
python action_helper.py test label/drawer
python action_helper.py docs label/drawer
```

## Example input

```yaml
part_id: example_plate
heading: PLATE
package: 40 x 20 mm
primary: 2 mm
details: [Rectangular plate, Example]
size: "1_5x1"
```

## Expected result

A standalone SVG sized in millimetres.

## Parameters

- part_id (string, required) Stable part ID used on the drawing.
- heading (string, required) Upper left category.
- package (string, required) Upper right size or variant.
- primary (string, required) Most prominent value.
- details (array, required) Up to three short strings.
- size (string, default 1_5x1, choices ['1_5x1', '3x2']) Physical format in inches.
- word_count (integer, default 4, choices [3, 4]) Use four words in Project Base and three for the electronics examples.
- footer (string, default inline, choices ['inline', 'stacked']) Use separate rows for words and code with up to two detail lines.

## Selection

```json
{"fields": {"label_style": ["drawer"]}}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

Use Arial Narrow Bold at actual size. Both formats share the same layout. The inline footer reserves 1.5 mm between the BIP39 phrase and the six hexadecimal digits on the smaller label. Use the same part_id and phrase length as the drawing. Shorten a value if it will not fit. Inspect the printed result after changing the font or using non-ASCII text. See the project build guide for printing instructions.

Set `footer: stacked` when font substitution makes the words run into the code. It reserves two rows for identifiers and leaves two rows for tool details. The stacked layout was checked with the three cordless tool labels using a sans-serif fallback.

## Local dependencies

- [`oomp_labels.py`](../../../oomp_labels.py)
- [`bip_39_wordlist.txt`](../../../bip_39_wordlist.txt)
