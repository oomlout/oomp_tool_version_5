"""Resolve a single geometry helper and supply only its declared inputs."""
from helper._framework.discovery import registry


def model_segments(**kwargs):
    kind = kwargs.get("model_kind", "catalogue")
    parameters = kwargs.get("parameters", {})
    overrides = kwargs.get("oobb_details", {})
    profile = kwargs.get("holder_profile", [])
    part_id = kwargs.get("oomp_id", kwargs.get("id", kind))
    if kind == "catalogue":
        return []
    part = {
        **kwargs,
        "id": part_id,
    }
    helper, _ = registry().select("three_d", part)
    if helper is None:
        raise ValueError(f"Missing geometry helper for {part_id} ({kind})")
    # Explicit CAD overrides take precedence over the part's measurements.
    values = {
        **kwargs,
        **parameters,
        "profile": profile,
        "kind": kind,
        **overrides,
        **overrides.get("parameters", {}),
    }
    inputs = {}
    for name in helper.data["inputs"]:
        if name in values:
            inputs[name] = values[name]
    try:
        return helper.run(**inputs)
    except (KeyError, ValueError, TypeError) as exc:
        raise ValueError(f"{part_id} / {helper.key} — {exc}") from exc
