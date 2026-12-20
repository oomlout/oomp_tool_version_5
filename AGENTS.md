# Part definitions

Create and maintain one [source definition](config/part_details/README.md) per part in
`config/part_details/<oomp-id>/working.yaml`. Read it before starting work on that part.

- Whenever you discover or correct a part detail, update that YAML in the same task. Record dimensions, units, tolerances, hole centres, clearances, material, identifiers, references and any other inputs needed for later builds. Keep the evidence and any uncertainty with the values. Preserve unrelated fields and existing notes.
- Keep part-specific values in the definition. Pass them into reusable Python recipes, drawings, labels and helpers. Use the field names and units expected by the consumer. Check for existing `oobb_details` overrides before changing a dimension. For tool helpers, edit `parameters` and verify the derived segments in `oobb_details`.
- Treat `parts_source/` and `parts/` as generated output. Never leave a discovery only in a generated file, a Python constant, a helper example, a research note or chat. The root `working_manual.yaml` is for older projects.
- Run `python working_oomp_populate.py` from the project root. Confirm that the new values reach `parts_source/<oomp-id>/working.yaml` and, for CAD, its `oobb_details`. Check the affected output when possible.

## Tool generation

For a cordless battery read the [battery guide](BATTERY_GUIDE.md), including the DCB184 review. For multiple packs follow its [batch procedure](BATTERY_GUIDE.md#batch-procedure). Expect online references for packs other than the DCB182. Check the case revision, keep the slide independent of the shell and verify that claimed surface details are visible in the built model.

For a cordless drill or driver, read [the drill and driver guide](DRILL_DRIVER_GUIDE.md) and its DCD778 review before choosing a profile. Account for every supplied view, compare visible landmarks with the generated model and verify the actual measured surfaces. Describe a generic body with fitted dimensions as a first pass until the photo review is complete.

Keep the populate, `working_oomp` and `working_<function>` pipeline. Use editable defaults at the top of `**kwargs` routines, verbose multiline dictionaries and named lists with one append per entry. Follow [helper authoring](helper/AGENTS.md) for recipe changes. Run the project tests and rebuild the affected parts. Keep catalogue-only tools free of generated geometry, drawings and images until requested.
