# ME495 Embedded Systems Homework 4
Author: Lal Celikbilek

The nubot_nav package maps a simulated robot's environment with slam_toolbox and navigates it with Nav2. The explore node sends random goals to Nav2 so the robot explores on its own.

## Quickstart
1. Manual exploration: `ros2 launch nubot_nav manual_explore.launch.xml`
2. Autonomous exploration: `ros2 launch nubot_nav explore.launch.xml`
3. Save the map: `ros2 run nav2_map_server map_saver_cli -f maps/map`

## Algorithm
Random exploration. The explore node picks a random point in the map, sends it to Nav2 as a goal, and when the goal finishes or fails, picks another.

Video 1 Manual exploration:

Video 2 Autonomous exploration:
