# Fold V0.2 · CAD prototype
The upper and lower structures reproduce the approved Fold silhouette. Dimensions are in millimetres. Positive Y runs from the hinge towards the player. The displayed pose is 105°. The pivot sits at Z=50 mm. A 20 mm offset neck joins each moving barrel to a 144 mm-wide lower lid spine. This arrangement lowers the open screen while maintaining the closed lid datum at Z=70 mm. The graphics on the preview screen are illustrative.

## Structure and service
A single open-back tablet frame carries the hinge load around its perimeter. Rounded side windows leave continuous upper and lower bands. Four rear corner ledges and four removable front ears capture the tablet envelope; line the permitted contact areas with soft pads. Confirm bezel, rail, vent and button locations on the actual tablet before fitting. Avoid loading glass. Eight short M3 screws engage 2.5 mm pilot holes intended for a tapped prototype. Fit and retention of the threads require coupon testing. Screw engagement must stay inside the 8 mm blind pilots.

Two 10 mm-wide underside ribs connect the front keeper to the rear crossmember. The rear spans both coaxial knuckles and leaves the grips free. The front keeper detaches via two M3 through-bolts with washers and nuts below the bridge. Select bolt length against the printed stack. The keeper, rails and crossmember require padded contact fitting. They do not establish secure capture against every extraction direction. Check the USB-C plug, antenna keep-out, rear buttons and puck interface with the proposed hardware installed.

The 4 mm axles represent pivot alignment. Free pins provide no holding torque. A rated metal torque hinge, axial capture, opening stops and a closed compression stop must be developed before supporting a real tablet. Evaluate the crossmember and cantilevered frame roots with a dummy load and check screw pull-out and creep at operating temperature. No structural load rating has been established.

## Ergonomics
Keep both original grips exposed. Start handling trials using an inert tablet surrogate and temporary adjustable support. In the illustrative load case, tablet mass is 710 g, controller mass is 292 g, printed components are treated as solid PETG at 1.27 g/cm³ and axles as solid steel at 7.85 g/cm³. Additional hardware and liners are excluded. Tablet and controller CG positions are assumed. A support line 60 mm forward of the hinge gives the combined moment on both hands. See balance.csv for angle sensitivity. An upright display moves load towards the assumed support line. Hand comfort, balance and fatigue require physical testing.

## Inspection and fabrication
Open the named STEP assembly in FreeCAD. STL files contain individual custom components at nominal CAD dimensions; place each on its bed face in the slicer. Check the brim allowance for the 218 mm-wide frame. Print retention and hinge coupons before printing the full frame. Exact static B-rep distances in clearance.csv refer to the Valve exterior in its supplied pose. A zero gap needs separate interference investigation. Motion sampling omits dynamic stick/trigger travel, tolerance stacks and elastic deflection.

From the repository root, run with the Python toolchain described in README:
```sh
PYTHONPATH=src python -m deck_pro.fold /path/to/SC_solid_stp_20260429.stp /path/to/output
python -m pytest -q
```

Controller CAD by Valve Corporation, from SteamHardware/SteamController revision e10919b4b86249817aaca1160aa136ef5622c533. The supplied controller is rigidly transformed and colored within the assembly. Combined STEP and preview: CC BY-NC-SA 4.0. See exports/fold/Valve-license.txt. Original project source retains its existing license.

## Initial engineering limits
The full-solid estimate for the custom plastic is about 214 g. At 105° the illustrative total is 1.22 kg and wrist moment about 0.93 Nm, increasing to 1.06 Nm at 120°. At 90° it drops to 0.76 Nm. For a vertical 2g equivalent load at closure, the estimated moving-assembly moment is 1.36 Nm for the pair, or about 0.68 Nm per hinge with ideal equal sharing. This load case omits torsion when carried in one hand. The bearing bores in this file are nominal axis gauges; use a supplier flange and bolt pattern when adapting it to torque hardware.

The offset lid shifts rearward when open. At 105° the full-solid scenario adds about 19 g and 0.18 Nm of wrist moment compared with the preceding CAD iteration. The bridge redirects lid loads into two rails between the hands. The proposed contact locations and measured neutral clearances are suitable for designing liner coupons. They cannot establish retention, tablet survival under impact, or safe opening under hand loads.

## Latest checks
The neutral controller STEP clears the assembled lid by 6.121 mm when closed. Six additional sampled poses from 30° to 135° return a minimum distance of 10.627 mm, at the hinge region. Saddle and keeper distances to the controller are 1.422 mm and 1.882 mm, respectively. These nominal gaps leave room for contact pads. Verify fastener heads and control travel in the installed configuration.
