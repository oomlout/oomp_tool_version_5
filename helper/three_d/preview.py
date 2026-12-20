"""Project the actual recipe for the local helper gallery."""
from helper.dimension.projection import project
from tool_model import solids


def preview(result):
    contours, low, high = project(solids(segments=result), rotation=[-24, 14, -72])
    width, height = high - low
    margin = max(width, height) * 0.06
    stroke = margin / 10
    paths = []
    for group in contours:
        loops = []
        for ring in group:
            points = " L".join(f"{x-low[0]:.3f},{high[1]-y:.3f}" for x, y in ring)
            loops.append(f"M{points} Z")
        paths.append(f'<path d="{" ".join(loops)}"/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-margin:g} {-margin:g} '
        f'{width+2*margin:g} {height+2*margin:g}"><g stroke="#164f50" stroke-width="{stroke:g}" '
        f'fill="#a7d4c8" fill-rule="evenodd" stroke-linejoin="round">{"".join(paths)}</g></svg>'
    )
