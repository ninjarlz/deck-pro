"""Illustrative load case. Replace mass and balance inputs with measurements."""
from .assembly import Layout, parts

def main():
    p = Layout()
    print("angle_deg,total_kg,cg_y_mm,cg_z_mm,hinge_pair_Nm_1g,wrist_pair_Nm_1g")
    for angle in (0,90,110,135):
        moments = [0.,0.]
        mass = torque = 0.
        for name,solid in parts(p,angle).items():
            m = {"panel_proxy":0.70,"controller_proxy":0.292}.get(name)
            if m is None:
                m = 0.015 if "pin" in name else solid.val().Volume()*1.27e-6
            c = solid.val().Center()
            mass += m
            moments[0] += m*c.y
            moments[1] += m*c.z
            if name in ("panel_proxy","tablet_frame"):
                torque += m*c.y*0.00981
        print(f"{angle},{mass:.3f},{moments[0]/mass:.1f},{moments[1]/mass:.1f},"
              f"{abs(torque):.3f},{abs(moments[0]-60*mass)*0.00981:.3f}")

if __name__ == "__main__":
    main()
