# Robot Vacuum, Part 3: facts behind the script

- **Tall wheels climb steps:** a plain wheel can only roll over a step lower than its own axle, so the wheels must be taller than twice the step.
- **Folding legs with wheels:** wheel-leg robot vacuums that climb stairs were shown at CES 2026 (Roborock Saros Rover, reported by Tom's Guide, Android Authority and others). Our robot is our own design.
- **Balance sensor:** gyroscope and accelerometer. A two-wheeled robot stays up by driving its wheels under its falling body.
- **3D camera:** projects dots of invisible light and works out distance from how the pattern shifts. The dots are drawn pink here so people can see them.
- **16 cm:** a common stair height; home stairs are usually about 15 to 20 cm.
- **Bending legs:** a longer stop means a smaller force, as with your knees.
