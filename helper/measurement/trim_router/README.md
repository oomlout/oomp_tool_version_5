# Trim router measurement worksheet

![Trim router measurement worksheet](examples/01_typical/preview.svg)

[Interactive guide](documentation.html) · [All helpers](../../README.md)

# measurement/trim_router

Record missing measurements on a bare trim router.

Avoid when a scaled model or hole pattern is needed.

## Source files relative to the project root

- [`helper/measurement/trim_router/working.py`](working.py)

## Run from the repository root

```sh
python action_helper.py example measurement/trim_router
python action_helper.py test measurement/trim_router
python action_helper.py docs measurement/trim_router
```

## Example input

```yaml
part:
  print_title: Example router
```

## Expected result

A schematic SVG with owner measurements and blanks for unverified dimensions.

## Parameters

- part (mapping, required) Catalogue record with a display title.

## Selection

```json
{}
```

## Verification

Verified · [Tests](test_working.py) · [Source](working.py) · [Metadata](helper.yaml) · [Usage](usage.md)

The diagram has no scale. Only owner-measured values are filled in. A blank field needs a physical check, including the metal diameter beneath the pad. The example tests the blank worksheet and the catalogue tests cover publication with the model.

## Local dependencies

No extra local files.
