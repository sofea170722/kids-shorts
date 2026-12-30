# Humanoid Robot, Part 2: facts behind the script

- **Touch sensors:** robot hands use fingertip pressure sensors to limit squeeze force and to feel slipping.
- **Planning:** an AI model breaks a spoken request into smaller tasks that the robot's motion controller can carry out one by one.
- **Look again:** closed-loop control. The camera image is read again and again during the reach, so the target can move.
- **Battery life:** today's humanoid robots usually run for a few hours on one charge, less under heavy work.
- **Self battery swap:** shown by UBTECH with the Walker S2 in 2025, which has two batteries so one keeps it running during the change. Our robot is our own design.
- **Shared learning:** a skill trained on one robot can be copied to others of the same type. New rooms and new objects still need practice.
- "24 / 7" means it can keep going by swapping batteries; real robots also stop for checks and repairs.
