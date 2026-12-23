# Tare Lab, Bench, Pocket renders (Blender 5 via bpy, Cycles CPU)
`lab7.py` builds all three models (env MODEL=lab|bench|pocket). `lab6.py` is the Lab-only version used so far. Args: `python3 lab7.py OUT.png W H SAMPLES`.
Env: MODEL, TXT (display text), PEAR=1 (pear on the pan), EXPL=0..1 (take-apart, 16 steps), EL / AZ / LENS / D / TGT (camera), OPEN (shield top pane).
Needs `pip install bpy --break-system-packages`. Transparent PNG out; `fin.py` fades the floor shadow, `integrate.py` crops to 4:3 for the site.
Set display text to match the spec: Lab 0.00 (0.01 g), Bench 0.0 (0.1 g), Pocket 0.0.
