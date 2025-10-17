"""Configuration and constants for the traffic simulator."""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum


class RoadDirection(Enum):
    """Road direction enumeration."""

    HORIZONTAL = 1  # Left to right (x-axis)
    VERTICAL = 2  # Top to bottom (y-axis)


@dataclass
class SimulationConfig:
    """Configuration for the simulation"""

    window_width: int = 1200
    window_height: int = 600
    fps: int = 60
    lane_height: int = 50
    num_lanes: int = 5
    car_width: int = 40
    car_height: int = 25
    max_speed: float = 5
    min_speed: float = 0
    acceleration: float = 0.5
    deceleration: float = 0.5
    spawn_rate: int = 10
    spawn_chance: float = 0.7
    traffic_light_x: Optional[float] = 1000.0  # Deprecated: use traffic_light_x_list
    red_duration: int = 200
    yellow_duration: int = 30
    green_duration: int = 100
    traffic_light_x_list: List[float] = field(default_factory=list)

    # Vertical road configuration
    enable_vertical_road: bool = True
    traffic_light_y_list: List[float] = field(default_factory=list)

    def __post_init__(self):
        if self.traffic_light_x is None:
            self.traffic_light_x = self.window_width // 2

        # If no horizontal traffic lights are configured, create default ones
        if not self.traffic_light_x_list:
            self.traffic_light_x_list = [
                self.window_width // 4,
                self.window_width // 2,
                (3 * self.window_width) // 4,
            ]

        # If no vertical traffic lights are configured, create default ones
        if not self.traffic_light_y_list and self.enable_vertical_road:
            self.traffic_light_y_list = [
                self.window_height // 4,
                self.window_height // 2,
                (3 * self.window_height) // 4,
            ]

    @property
    def road_width(self) -> int:
        """Width of horizontal road (in terms of lanes)."""
        return self.num_lanes * self.lane_height

    @property
    def vertical_road_width(self) -> int:
        """Width of vertical road (in terms of lanes)."""
        return self.num_lanes * self.lane_height


class ColorScheme:
    """Color constants"""

    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    GRAY = (50, 50, 50)
    LIGHT_GRAY = (100, 100, 100)
    RED = (255, 0, 0)
    GREEN = (0, 200, 0)
    YELLOW = (255, 255, 0)
    BLUE = (100, 150, 255)
    DARK_RED = (180, 0, 0)
