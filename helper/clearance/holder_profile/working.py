from helper.dimension.tool_orthographic.working import drawing


def action(**kwargs):
    part = kwargs["part"]
    segments = part["holder_profile"]
    if not segments:
        raise ValueError("Missing holder profile")
    return drawing(part=part, segments=segments, label="Holder clearance profile")


def preview(result):
    return result
