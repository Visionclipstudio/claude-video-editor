"""Render a .blend (or a bare STL on a neutral studio set) as PNG frames with a transparent background.

  blender -b scene.blend --factory-startup -P render_alpha.py -- --out frames --size 1080x1920 --fps 30 --frames 1-90
  blender -b --factory-startup -P render_alpha.py -- --stl part.stl --color 0.03,0.16,0.15 --out frames --frames 1-90

--engine eevee (default, fast) | cycles (glass, realistic reflections). --still N renders one frame for approval.
The STL mode centres the part, scales it to 2 units, lights it and turns it 360 degrees over the frame range.
"""
import argparse, math, os, sys, time
import bpy
from mathutils import Vector

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True); ap.add_argument("--stl"); ap.add_argument("--color", default="0.8,0.8,0.8")
ap.add_argument("--size", default="1080x1920"); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--frames", default="1-90"); ap.add_argument("--still", type=int)
ap.add_argument("--engine", choices=["eevee", "cycles"], default="eevee"); ap.add_argument("--samples", type=int, default=64)
a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
f0, f1 = map(int, a.frames.split("-")); W, H = map(int, a.size.split("x"))

if a.stl:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.stl_import(filepath=os.path.abspath(a.stl))
    S = bpy.context.scene; o = bpy.context.selected_objects[0]
    v = [Vector(c) for c in o.bound_box]; lo = Vector(map(min, zip(*v))); hi = Vector(map(max, zip(*v)))
    k = 2 / max(hi - lo); mid = (lo + hi) / 2
    for p in o.data.vertices: p.co = (p.co - mid) * k
    bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_auto_smooth()
    m = bpy.data.materials.new("mat"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*map(float, a.color.split(",")), 1); b.inputs["Roughness"].default_value = .3
    o.data.materials.clear(); o.data.materials.append(m)
    def aim(ob, loc):
        ob.location = loc; ob.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(ob)
    for n, loc, size, e in (("key", (-4, -3, 4), 2, 500), ("fill", (4, -4, 2), 4, 150), ("rim", (2, 4, 3), 2, 300)):
        l = bpy.data.lights.new(n, "AREA"); l.size = size; l.energy = e; aim(bpy.data.objects.new(n, l), loc)
    S.world = bpy.data.worlds.new("w"); S.world.color = (.2, .2, .2)
    c = bpy.data.cameras.new("cam"); c.lens = 60; co = bpy.data.objects.new("cam", c)
    d = 1.45 / (18 / c.lens * min(W, H) / max(W, H)); aim(co, (0, -d * .92, d * .38)); S.camera = co
    o.rotation_euler[2] = 0; o.keyframe_insert("rotation_euler", frame=f0)
    o.rotation_euler[2] = 2 * math.pi; o.keyframe_insert("rotation_euler", frame=f1 + 1)

S = bpy.context.scene; r = S.render
if not S.camera: sys.exit("ERROR: the scene has no camera")
r.engine = "CYCLES" if a.engine == "cycles" else "BLENDER_EEVEE"
if a.engine == "cycles":
    p = bpy.context.preferences.addons["cycles"].preferences
    for t in ("OPTIX", "CUDA"):
        try: p.compute_device_type = t; p.get_devices()
        except TypeError: continue
        for dv in p.devices: dv.use = dv.type == t
        if any(dv.use for dv in p.devices): S.cycles.device = "GPU"; break
    S.cycles.samples = a.samples; S.cycles.use_denoising = True
else: S.eevee.taa_render_samples = a.samples
r.film_transparent = True; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.fps = a.fps
r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
out = os.path.abspath(a.out); os.makedirs(out, exist_ok=True); t = time.time()
if a.still is not None:
    S.frame_set(a.still); r.filepath = os.path.join(out, "still.png"); bpy.ops.render.render(write_still=True); n = 1
else:
    S.frame_start, S.frame_end = f0, f1; r.filepath = os.path.join(out, "f_####"); bpy.ops.render.render(animation=True); n = f1 - f0 + 1
print(f"DONE {a.engine} {n} frames, {(time.time() - t) / n:.2f} s/frame")
