# ME495 Embedded Systems Homework 4
Author: Lal Celikbilek

The nubot_nav package maps a simulated robot's environment with slam_toolbox and navigates it with Nav2. The explore node sends random goals to Nav2 so the robot explores on its own.

## Quickstart
1. Manual exploration: `ros2 launch nubot_nav manual_explore.launch.xml`
2. Autonomous exploration: `ros2 launch nubot_nav explore.launch.xml`
3. Save the map: `ros2 run nav2_map_server map_saver_cli -f maps/map`

## Algorithm
Random exploration. The explore node picks a random point in the map, sends it to Nav2 as a goal, and when the goal finishes or fails, picks another.

Video Autonomous exploration:
https://github.com/user-attachments/assets/596baa15-ed2b-4f9f-9d8e-d38d3382404c
(video is in 4x speed)


## Notes:

Size of nubot body:
<!-- <box size="2.01142 1 0.568726" /> -->
Footprint: the robot body is 2.01142 x 1 m and the wheels extend past it
Nav2 footprint is a rectangle from x = -1.15 to 0.95 and y = -0.85 to 0.85
Inflation radius is 1.5 m
