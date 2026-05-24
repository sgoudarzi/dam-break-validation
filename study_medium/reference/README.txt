REFERENCE DATA FOR DAM-BREAK-WITH-OBSTACLE VALIDATION
=====================================================

The CSV files here are TEMPLATES. They ship with header rows and a couple of
anchor points only. Populate them with digitized values from the sources below
before citing the validation in your portfolio. Do NOT trust placeholder rows.

Recommended digitizer: WebPlotDigitizer (automeris.io) on the published figures.

------------------------------------------------------------------------------
1) koshizuka_oka_1996_front.csv  -- surge-front (leading-edge) kinematics
   Source: Koshizuka, S. & Oka, Y. (1996), "Moving-Particle Semi-implicit
           Method for Fragmentation of Incompressible Fluid", Nuclear Science
           and Engineering 123(3), 421-434.
   Also commonly cross-checked against:
           Martin, J.C. & Moyce, W.J. (1952), Phil. Trans. R. Soc. A 244.
   Non-dimensionalisation used by validate.py:
           T = t * sqrt(2 g / L),  Z = x_front / L,  with L = 0.146 m.
   Columns: T_star , Z_over_L

------------------------------------------------------------------------------
2) lobovsky_2014_pressure.csv    -- impact pressure on the obstacle face
   Source: Lobovsky, L. et al. (2014), "Experimental investigation of dynamic
           pressure loads during dam break", J. Fluids and Structures 48, 407-434.
   Note: Lobovsky's canonical layout measures pressure on the downstream END
         WALL, not a mid-tank obstacle. Use it for the pressure MAGNITUDE/shape
         of the impact peak and the dimensionless pressure scaling
           P_star = p / (rho g H),  T = t * sqrt(g / H),  H = column height 0.292 m.
         For obstacle-specific data, the closest published sets are
         Ubbink (1997, PhD thesis, Imperial College) and Hu & Kashiwagi (2004).
   Columns: T_star , P_star
