"""Rendering system for the traffic simulator."""

from typing import List, TYPE_CHECKING

import pygame

from config import ColorScheme
from interfaces import ITrafficLight, IVehicle

if TYPE_CHECKING:
    from config import SimulationConfig
    from vehicle import Car


class RoadRenderer:
    """Renders the road."""

    def __init__(self, config: "SimulationConfig"):
        """Initialize the road renderer.

        Args:
            config: Simulation configuration
        """
        self._config = config

    def draw(self, screen: pygame.Surface) -> None:
        """Draw road lanes (both horizontal and vertical)."""
        # Draw horizontal lanes
        for lane in range(self._config.num_lanes):
            y = lane * self._config.lane_height
            pygame.draw.rect(
                screen,
                ColorScheme.LIGHT_GRAY,
                (0, y, self._config.window_width, self._config.lane_height),
            )

            # Horizontal lane dividers
            if lane < self._config.num_lanes - 1:
                pygame.draw.line(
                    screen,
                    ColorScheme.WHITE,
                    (0, y + self._config.lane_height),
                    (self._config.window_width, y + self._config.lane_height),
                    2,
                )

        # Draw vertical lanes if enabled
        if self._config.enable_vertical_road:
            for lane in range(self._config.num_lanes):
                x = lane * self._config.lane_height
                pygame.draw.rect(
                    screen,
                    ColorScheme.LIGHT_GRAY,
                    (x, 0, self._config.lane_height, self._config.window_height),
                )

                # Vertical lane dividers
                if lane < self._config.num_lanes - 1:
                    pygame.draw.line(
                        screen,
                        ColorScheme.WHITE,
                        (x + self._config.lane_height, 0),
                        (x + self._config.lane_height, self._config.window_height),
                        2,
                    )


class TrafficLightZoneRenderer:
    """Renders traffic light detection zones."""

    def __init__(self, config: "SimulationConfig"):
        """Initialize the traffic light zone renderer.

        Args:
            config: Simulation configuration
        """
        self._config = config

    def draw(self, screen: pygame.Surface, traffic_lights: List[ITrafficLight]) -> None:
        """Draw traffic light zones for all lights."""
        horizontal_light_y = self._config.road_width + 20

        for traffic_light in traffic_lights:
            x, y = traffic_light.position

            # Determine if this is a horizontal or vertical traffic light
            # Horizontal lights are positioned at y = road_width + 20
            # Vertical lights are positioned at x = vertical_road_width + 20

            if abs(y - horizontal_light_y) < 5:
                # Draw vertical line for horizontal traffic light
                pygame.draw.line(
                    screen, ColorScheme.RED, (x, 0), (x, self._config.road_width), 2
                )
            else:
                # Draw horizontal line for vertical traffic light
                pygame.draw.line(
                    screen,
                    ColorScheme.RED,
                    (0, y),
                    (self._config.vertical_road_width, y),
                    2,
                )


class SceneRenderer:
    """Coordinates rendering of all scene elements."""

    def __init__(self, screen: pygame.Surface, config: "SimulationConfig"):
        """Initialize the scene renderer.

        Args:
            screen: Pygame surface to render to
            config: Simulation configuration
        """
        self._screen = screen
        self._config = config
        self._road_renderer = RoadRenderer(config)
        self._zone_renderer = TrafficLightZoneRenderer(config)

    def render(
        self, traffic_lights: List[ITrafficLight], vehicles: List[IVehicle]
    ) -> None:
        """Render entire scene.

        Args:
            traffic_lights: List of traffic lights to render
            vehicles: List of vehicles to render
        """
        self._screen.fill(ColorScheme.GRAY)
        self._road_renderer.draw(self._screen)
        self._zone_renderer.draw(self._screen, traffic_lights)

        # Draw all traffic lights
        for traffic_light in traffic_lights:
            traffic_light.draw(self._screen)

        for vehicle in vehicles:
            vehicle.draw(self._screen)

        pygame.display.flip()


class StatisticsCollector:
    """Collects simulation statistics."""

    def __init__(self, config: "SimulationConfig"):
        """Initialize the statistics collector.

        Args:
            config: Simulation configuration
        """
        self._config = config

    def get_statistics(
        self,
        vehicles: List["Car"],
        traffic_lights: List[ITrafficLight],
        frame_count: int,
    ) -> List[str]:
        """Get current statistics.

        Args:
            vehicles: List of vehicles in simulation
            traffic_lights: List of traffic lights
            frame_count: Current frame count

        Returns:
            List of statistics strings
        """
        avg_speed = sum(v.speed for v in vehicles) / max(1, len(vehicles))

        # Get first light info for display
        light_info = "N/A"
        if traffic_lights:
            first_light = traffic_lights[0]
            light_info = (
                f"{first_light.state.name} ({first_light.timer})"
                if hasattr(first_light, "state")
                else "N/A"
            )

        stats = [
            f"Cars: {len(vehicles)}",
            f"Traffic Lights: {len(traffic_lights)}",
            f"Light 1: {light_info}",
            f"Green Duration: {self._config.green_duration}",
            f"Avg Speed: {avg_speed:.2f}",
            "",
            "Controls:",
            "SPACE: Pause/Resume",
            "S: Toggle Stats",
            "UP/DOWN: Adjust Green Light",
            "R: Reset",
        ]
        return stats


class UIRenderer:
    """Renders UI elements."""

    def __init__(self, config: "SimulationConfig"):
        """Initialize the UI renderer.

        Args:
            config: Simulation configuration
        """
        self._config = config
        self._font = pygame.font.Font(None, 20)

    def render_stats(self, screen: pygame.Surface, stats: List[str]) -> None:
        """Render statistics on screen.

        Args:
            screen: Pygame surface to render to
            stats: List of statistic strings
        """
        y_offset = 10
        for stat in stats:
            text = self._font.render(stat, True, ColorScheme.WHITE)
            screen.blit(text, (10, y_offset))
            y_offset += 25
