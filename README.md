# Deck Pro Fold

An open-back Legion Go 2 lid folds over a removable second-generation Steam Controller. The current CAD uses an offset hinge spine, four wraparound guards and a detachable central keeper. Fit and load capacity still require prototype testing.

![Fold CAD at 105 degrees](exports/previews/fold-cad.png)

[STEP assembly](exports/fold/deck-pro-fold.step) · [STL parts and measurements](exports/fold) · [Build and engineering notes](docs/fold.md) · [Approved visual concept](exports/previews/deck-pro-fold.png)

The assembled Fold STEP and product renders include controller geometry by Valve Corporation and are distributed under [CC BY-NC-SA 4.0](exports/fold/Valve-license.txt).

## Semi-open base with forward pivot

![Semi-open base with the official Valve controller](exports/previews/semi-open.png)

This alternative brings the screen 25 mm closer to the player at the same grip and opening angle. [Design comparison](docs/semi-open.md) · [Assembly STEP](exports/semi-open/deck-pro-fold.step) · [Prototype parts](exports/semi-open)

## Reinforced lower shell

A ribbed lower skin connects the forward hinge supports and central saddle, with an opening between the grips. [Underside view](exports/previews/reinforced-underside.png) · [STEP assembly](exports/reinforced/deck-pro-fold.step) · [Section, mass and ergonomic comparison](docs/reinforced.md)

## Earlier envelope study

V0.1 parametric feasibility assembly for a clamshell pairing the Legion Go 2 tablet with the second-generation Steam Controller. The STEP contains eight named solids. Both devices are rectangular study envelopes. The STL parts are suitable for unloaded geometry inspection only.

![Open layout](exports/previews/open_front.png)

## Reproduce
Tested on Linux with CPython 3.12. From the repository root:
```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock
PYTHONPATH=src .venv/bin/python -m deck_pro.export
PYTHONPATH=src .venv/bin/python -m deck_pro.balance > exports/balance.csv
.venv/bin/python -m pytest -q --junitxml=exports/validation.xml
```

Open [the STEP assembly](exports/step/open.step) in FreeCAD. Inspect [the nine CAD views](exports/previews), [four prototype meshes](exports/stl), [geometric test report](exports/validation.xml) and [load cases](exports/balance.csv). Change Layout in src/deck_pro/assembly.py to explore envelope sizes and pivot offsets. The default study envelopes are 206 × 136.7 × 22.95 mm (Lenovo PSREF) and 159 × 111 × 65 mm (Valve STEP bounds rounded up). Device contact surfaces and operating clearances remain unverified.

[Source and license audit](references/README.md) · [Engineering assumptions and risks](docs/engineering.md) · [Measurement worksheet](docs/measurements.md)

## Next iteration
Validate hardware references and collect the worksheet dimensions. Print short rail and saddle coupons. Select a rated metal hinge and design positive retention, stops and modular anti-rotation keys before building a loaded prototype. Keyboard and dock modules follow validation of the gaming interface.

Apache-2.0 covers original project code, documentation and generated study geometry. Product names identify the intended hardware. No vendor models are included.
