"""Read-only validation for Neuro-sama Fan Model v1.0 (internal Rig v6 / R62).

Usage:
  blender --background --factory-startup --disable-autoexec models/Neuro-sama_Fan_Rig_v6.blend --python tools/validate_v6.py
"""
import hashlib
import pathlib
import bpy

p = pathlib.Path(bpy.data.filepath)
if p.name != "Neuro-sama_Fan_Rig_v6.blend":
    raise SystemExit("Unexpected filename: " + p.name)

digest = hashlib.sha256(p.read_bytes()).hexdigest()
bones = sum(len(a.bones) for a in bpy.data.armatures)
keys = sum(len(k.key_blocks) for k in bpy.data.shape_keys)
driver_count = sum(len(o.animation_data.drivers) for o in bpy.data.objects if o.animation_data)
texts = {t.name: t.as_string() for t in bpy.data.texts}

expected_hash = "798a850f6be6369472c980f5f554cdcb707031a2a22901789431db1192ee0e35"
checks = {
    "v6 SHA-256 is exact": digest == expected_hash,
    "file size is 40,859,355 bytes": p.stat().st_size == 40859355,
    "one armature with 687 bones": len(bpy.data.armatures) == 1 and bones == 687,
    "210 shape-key datablocks / 1513 points including bases": len(bpy.data.shape_keys) == 210 and keys == 1513,
    "69 materials": len(bpy.data.materials) == 69,
    "seven actions": len(bpy.data.actions) == 7,
    "six cameras": len(bpy.data.cameras) == 6,
    "600 mesh datablocks": len(bpy.data.meshes) == 600,
    "1163 objects": len(bpy.data.objects) == 1163,
    "no images": len(bpy.data.images) == 0,
    "no fonts": len(bpy.data.fonts) == 0,
    "no sounds": len(bpy.data.sounds) == 0,
    "no movie clips": len(bpy.data.movieclips) == 0,
    "no linked libraries": len(bpy.data.libraries) == 0,
    "two documentation texts": set(texts) == {"NEURO GUIDE  ·  使用说明", "RIPTIDE · 绑定说明"},
    "no executable embedded texts": all(not t.use_module for t in bpy.data.texts),
    "guide says unofficial fan model and reference art removed": "非官方同人模型" in texts.get("NEURO GUIDE  ·  使用说明", "") and "已移除原始参考图" in texts.get("NEURO GUIDE  ·  使用说明", ""),
    "guide excludes underwater stage/music/original art": all(term in texts.get("NEURO GUIDE  ·  使用说明", "") for term in ("水下舞台", "音乐", "原画不在本文件中")),
    "75 driver expressions": driver_count == 75,
}
for label, ok in checks.items():
    print(("PASS" if ok else "FAIL") + " | " + label)
print("Blender:", bpy.app.version_string)
print("File:", p.name, "bytes:", p.stat().st_size)
print("SHA-256:", digest)
print("Bones:", bones, "Shape-key points incl. bases:", keys, "Materials:", len(bpy.data.materials), "Actions:", len(bpy.data.actions), "Cameras:", len(bpy.data.cameras))
if not all(checks.values()):
    raise SystemExit("v6 release validation failed")
print("OK: Neuro-sama Fan Model v1.0 / Rig v6 validated")
