"""Read-only sanity check for the public R45 Blender projects.

Usage:
  blender --background --factory-startup --disable-autoexec models/Neuro_Sculta_Profile.blend --python tools/validate_blend.py

Exits nonzero if the file does not match the public release expectations.
The script does not save or modify the .blend file.
"""
import pathlib
import sys

import bpy

name = pathlib.Path(bpy.data.filepath).name
expected = {
    "Neuro_Sculta_Profile.blend": 7,
    "Neuro_Sculta_Profile_Turntable.blend": 8,
    "Neuro_Sculta_Profile_Motion.blend": 9,
}
if name not in expected:
    raise SystemExit("Unexpected filename: " + name)

checks = {
    "public object count is 589": len(bpy.data.objects) == 589,
    "mesh datablocks are 580": len(bpy.data.meshes) == 580,
    "one armature with 59 bones": len(bpy.data.armatures) == 1 and len(bpy.data.armatures[0].bones) == 59,
    "66 materials": len(bpy.data.materials) == 66,
    "six cameras": len(bpy.data.cameras) == 6,
    "expected action count": len(bpy.data.actions) == expected[name],
    "no packed or external images": len(bpy.data.images) == 0,
    "no fonts": len(bpy.data.fonts) == 0,
    "no sounds": len(bpy.data.sounds) == 0,
    "no movie clips": len(bpy.data.movieclips) == 0,
    "no linked libraries": len(bpy.data.libraries) == 0,
    "one public embedded guide": len(bpy.data.texts) == 1 and bpy.data.texts[0].name == "NEURO GUIDE · 公开版说明",
    "embedded guide mentions unofficial fan work and attribution": all(
        phrase in bpy.data.texts[0].as_string() for phrase in ("非官方", "Vedal987", "README.md / LICENSE")
    ),
    "no executable text blocks": not any(t.use_module for t in bpy.data.texts),
    "exactly one scene": len(bpy.data.scenes) == 1,
}

for label, ok in checks.items():
    print(("PASS" if ok else "FAIL") + " | " + label)

print("Blender:", bpy.app.version_string)
print("File:", name)
print("Objects:", len(bpy.data.objects), "Mesh datablocks:", len(bpy.data.meshes))
print("Armatures:", len(bpy.data.armatures), "Bones:", len(bpy.data.armatures[0].bones))
print("Actions:", len(bpy.data.actions), "Materials:", len(bpy.data.materials), "Cameras:", len(bpy.data.cameras))
if not all(checks.values()):
    raise SystemExit("Release validation failed")
print("OK: public release model validated")
