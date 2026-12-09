# Reinforced lower shell

This variant adds a 2.8 mm bottom skin with rounded corners, two longitudinal ribs and two diagonal webs to the forward-pivot saddle. Two vertical walls and a 2.4 mm lower flange close the rear beam section below the metal axle seats. The front keeper remains removable. Its lower nut access holes pass through the added skin. The lid, controller pose, hinge axis and hand support line match the semi-open build.

[Assembly STEP](../exports/reinforced/deck-pro-fold.step) · [Printable components](../exports/reinforced) · [Underside preview](../exports/previews/reinforced-underside.png)

## Where stiffness changes

The cross-section comparison cuts both rear beams at X = 0 in the identical Y = −8 to +10 mm window. The calculation integrates area about each section's centroidal Y axis. The result increases from 972 to 4,917 mm⁴, a factor of 5.06. Under the same homogeneous material modulus, local bending rigidity EI scales with the reported second moment of area. Real printed walls depend on orientation, infill, temperature and bonding. This section calculation does not predict assembly deflection, ultimate load, screw pull-out or fatigue. The diagonals connect the side shoulders to the central belly. Torsional rigidity of the full cradle remains unmeasured.

[Section properties](../exports/reinforced/section.csv)

## Hand clearance and balance

The belly perimeter and its central opening have a 0.8 mm edge radius, and the added shell narrows between the handles on the player's side. The regression test keeps added material out of two 55 × 70 mm grip-side prisms, with their inner boundaries at |X| = 37.5 mm and their rear boundary at Y = 50 mm. These are geometric comparison regions. Rear button reach, finger insertion, hand sizes and simultaneous trigger use need an inert-device trial. The central opening does not guarantee puck access.

Full-solid PETG estimates give 168.2 g for the revised saddle and 115.2 g for the semi-open saddle. At 105° both designs use identical device masses and hinge geometry. The combined wrist moment rises from 0.721 to 0.737 Nm as total mass rises from 1.257 to 1.310 kg. The new skin gives a continuous central support surface when held or rested on a lap. Comfort has not been measured.

[Load cases](../exports/reinforced/balance.csv) · [Neutral shell clearances](../exports/reinforced/clearance.csv)

## Reproduction and prototype checks

From the checkout with the documented CadQuery environment:
```sh
PYTHONPATH=src python -m deck_pro.fold --reinforced /path/to/SC_solid_stp_20260429.stp exports/reinforced
PYTHONPATH=src python -m deck_pro.beam_section > exports/reinforced/section.csv
python -m pytest -q
```

Check the slicer's bridging over the rear channel and continuous perimeter paths between the side walls and hinge seats. Compare both saddles with identical print settings and a dummy tablet. Use the same applied moment and measure relative displacement between the handle supports and the two hinge seats before cycling or loading real hardware. The assembly's axles remain placeholders for rated torque hinges. Valve controller exterior and derived assembly and renders are subject to [CC BY-NC-SA 4.0](../exports/fold/Valve-license.txt).
