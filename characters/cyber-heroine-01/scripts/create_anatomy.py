"""Run inside Blender 5.3 with MPFB 2.0.18 enabled.
Creates an isolated anatomy scene and exports it without saving over the original project.
"""
import bpy
from pathlib import Path
from bl_ext.user_default.mpfb.services import HumanService, TargetService

root = Path.home() / "Documents" / "THE_CASE_CyberHero"
root.mkdir(exist_ok=True)
original = bpy.context.window.scene
assert bpy.context.mode == "OBJECT"
scene = bpy.data.scenes.new("Cyber Heroine 01 - Anatomy")
try:
    bpy.context.window.scene = scene
    macro = TargetService.get_default_macro_info_dict()
    macro.update(gender=0.0, age=0.5, muscle=0.60, weight=0.44, proportions=0.55, height=0.53)
    macro["race"] = {"asian": 0.0, "caucasian": 1.0, "african": 0.0}
    human = HumanService.create_human(scale=0.1, macro_detail_dict=macro)
    human.name = "CH01_Anatomy_Base"
    bpy.context.view_layer.update()
    assert len(human.data.vertices) > 1000
    human["production_stage"] = "Anatomy base only; face and costume not yet matched to reference"
    human["reference_features"] = "Adult woman; short tight copper curls; blue eyes; freckles; white futuristic armor"
    out = root / "CH01_anatomy_v001.blend"
    if out.exists():
        raise FileExistsError(out)
    bpy.data.libraries.write(str(out), {scene}, path_remap="RELATIVE_ALL", fake_user=True, compress=True)
    with bpy.data.libraries.load(str(out), link=False) as (source, dest):
        assert scene.name in source.scenes
        assert human.name in source.objects
    print("SAVED", out, len(human.data.vertices), len(human.data.polygons))
finally:
    bpy.context.window.scene = original
