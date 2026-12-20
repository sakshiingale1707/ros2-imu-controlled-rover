#!/usr/bin/env python3

from pathlib import Path

output = Path(__file__).parent / "rover_maze.world"

WALL_HEIGHT = 0.8
WALL_THICKNESS = 0.15


def make_box(name, x, y, sx, sy, sz, color, collision=True):
    collision_xml = ""

    if collision:
        collision_xml = f"""
        <collision name="{name}_collision">
          <geometry>
            <box><size>{sx} {sy} {sz}</size></box>
          </geometry>
        </collision>
        """

    return f"""
    <model name="{name}">
      <static>true</static>
      <pose>{x} {y} {sz / 2} 0 0 0</pose>
      <link name="{name}_link">
        {collision_xml}
        <visual name="{name}_visual">
          <geometry>
            <box><size>{sx} {sy} {sz}</size></box>
          </geometry>
          <material>
            <ambient>{color}</ambient>
            <diffuse>{color}</diffuse>
          </material>
        </visual>
      </link>
    </model>
    """


def make_marker(name, x, y, color):
    return f"""
    <model name="{name}">
      <static>true</static>
      <pose>{x} {y} 0.02 0 0 0</pose>
      <link name="{name}_link">
        <visual name="{name}_visual">
          <geometry>
            <box><size>0.8 0.8 0.04</size></box>
          </geometry>
          <material>
            <ambient>{color}</ambient>
            <diffuse>{color}</diffuse>
          </material>
        </visual>
      </link>
    </model>
    """


world = """<?xml version="1.0"?>
<sdf version="1.6">
  <world name="rover_obstacle_course">

    <include>
      <uri>model://ground_plane</uri>
    </include>

    <include>
      <uri>model://sun</uri>
    </include>

    <physics type="ode">
      <max_step_size>0.001</max_step_size>
      <real_time_update_rate>1000</real_time_update_rate>
    </physics>

    <scene>
      <ambient>0.45 0.45 0.45 1</ambient>
      <background>0.12 0.15 0.19 1</background>
      <shadows>true</shadows>
    </scene>
"""

# Outer safety boundaries: 16 m x 12 m
world += make_box(
    "north_boundary", 0, 6, 16, WALL_THICKNESS,
    WALL_HEIGHT, "0.45 0.48 0.52 1"
)
world += make_box(
    "south_boundary", 0, -6, 16, WALL_THICKNESS,
    WALL_HEIGHT, "0.45 0.48 0.52 1"
)
world += make_box(
    "west_boundary", -8, 0, WALL_THICKNESS, 12,
    WALL_HEIGHT, "0.45 0.48 0.52 1"
)
world += make_box(
    "east_boundary", 8, 0, WALL_THICKNESS, 12,
    WALL_HEIGHT, "0.45 0.48 0.52 1"
)

# Four separated obstacles
world += make_box(
    "obstacle_1", -2.5, -1.5, 1.0, 1.0, 0.6,
    "0.85 0.25 0.20 1"
)
world += make_box(
    "obstacle_2", 0.5, 1.0, 1.2, 1.2, 0.8,
    "0.95 0.60 0.10 1"
)
world += make_box(
    "obstacle_3", 3.0, -1.5, 1.5, 0.8, 0.6,
    "0.20 0.45 0.85 1"
)
world += make_box(
    "obstacle_4", 3.5, 3.0, 0.8, 1.5, 0.8,
    "0.20 0.70 0.35 1"
)

# Green start marker and blue finish marker
world += make_marker(
    "start_marker", -6.5, -4.5, "0.1 0.8 0.2 1"
)
world += make_marker(
    "goal_marker", 6.5, 4.5, "0.1 0.3 1.0 1"
)

world += """
  </world>
</sdf>
"""

output.write_text(world, encoding="utf-8")
print(f"Obstacle course created: {output}")
