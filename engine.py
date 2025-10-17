"""Simulation engine and main application."""

from typing import List, TYPE_CHECKING

import pygame

from config import SimulationConfig
from traffic_light import TrafficLightStateMachine, TrafficLight
from behaviors import DrivingContext
from managers import CarSpawner, CarFactory, InputHandler
from rendering import SceneRenderer, StatisticsCollector, UIRenderer
from interfaces import ITrafficLight

if TYPE_CHECKING:
    from vehicle import Car


class SimulationEngine:
    """Core simulation logic."""

    def __init__(self, config: SimulationConfig):
        """Initialize the simulation engine.

        Args:
            config: Simulation configuration
        """
        self._config = config
        self._vehicles: List["Car"] = []
        self._traffic_lights: List[ITrafficLight] = []  # Support multiple lights
        self._paused = False
        self._frame_count = 0

    def initialize(self) -> None:
        """Initialize simulation with multiple traffic lights."""
        self._traffic_lights = []

        # Create horizontal traffic lights at configured x positions
        for i, light_x in enumerate(self._config.traffic_light_x_list):
            # Create state machine for each light
            # Offset the timing so lights don't all turn red/green simultaneously
            offset_timer = (i * self._config.green_duration) // len(
                self._config.traffic_light_x_list
            )

            state_machine = TrafficLightStateMachine(
                self._config.red_duration,
                self._config.yellow_duration,
                self._config.green_duration,
            )

            # Apply offset to create traffic coordination
            state_machine.timer = (
                state_machine.timer - offset_timer
            ) % state_machine.timer

            traffic_light = TrafficLight(
                light_x, self._config.road_width + 20, state_machine
            )
            self._traffic_lights.append(traffic_light)

        # Create vertical traffic lights if enabled
        if self._config.enable_vertical_road:
            for i, light_y in enumerate(self._config.traffic_light_y_list):
                # Create state machine for each vertical light
                # Offset timing similarly to horizontal lights
                offset_timer = (i * self._config.green_duration) // len(
                    self._config.traffic_light_y_list
                )

                state_machine = TrafficLightStateMachine(
                    self._config.red_duration,
                    self._config.yellow_duration,
                    self._config.green_duration,
                )

                # Apply offset
                state_machine.timer = (
                    state_machine.timer - offset_timer
                ) % state_machine.timer

                # Position vertical traffic light at y coordinate, with x offset
                traffic_light = TrafficLight(
                    self._config.vertical_road_width + 20, light_y, state_machine
                )
                self._traffic_lights.append(traffic_light)

    @property
    def vehicles(self) -> List["Car"]:
        """Get list of vehicles."""
        return self._vehicles

    @property
    def traffic_lights(self) -> List[ITrafficLight]:
        """Get all traffic lights."""
        return self._traffic_lights

    @property
    def traffic_light(self) -> ITrafficLight:
        """Get the first traffic light (for backwards compatibility)."""
        return self._traffic_lights[0] if self._traffic_lights else None  # type: ignore

    @property
    def is_paused(self) -> bool:
        """Check if simulation is paused."""
        return self._paused

    @property
    def frame_count(self) -> int:
        """Get current frame count."""
        return self._frame_count

    def toggle_pause(self) -> None:
        """Toggle pause state."""
        self._paused = not self._paused

    def update(self, spawner: CarSpawner) -> None:
        """Update simulation state.

        Args:
            spawner: Car spawner for creating new vehicles
        """
        if self._paused:
            return

        # Spawn cars
        spawner.update(self._vehicles)

        # Update all traffic lights
        for traffic_light in self._traffic_lights:
            traffic_light.update()

        # Update vehicles with awareness of all traffic lights
        context = DrivingContext(
            config=self._config,
            traffic_lights=self._traffic_lights,  # Pass all lights
            nearby_vehicles=self._vehicles,
        )

        for vehicle in self._vehicles[:]:
            vehicle.update(context)

            # Remove off-screen vehicles
            if vehicle.is_off_screen():
                self._vehicles.remove(vehicle)

        self._frame_count += 1

    def reset(self) -> None:
        """Reset simulation state."""
        self._vehicles = []
        self._frame_count = 0
        self._paused = False

        # Reinitialize traffic lights
        self.initialize()

    def adjust_green_light_duration(self, delta: int) -> None:
        """Adjust green light duration for all lights.

        Args:
            delta: Amount to adjust green light duration
        """
        for traffic_light in self._traffic_lights:
            if isinstance(traffic_light, TrafficLight):
                traffic_light.adjust_green_duration(delta)


class TrafficSimulatorApp:
    """Main application coordinator."""

    def __init__(self, config: SimulationConfig = None):
        """Initialize the application.

        Args:
            config: Simulation configuration (uses default if None)
        """
        self._config = config or SimulationConfig()

        # Initialize pygame components
        self._screen = pygame.display.set_mode(
            (self._config.window_width, self._config.window_height)
        )
        pygame.display.set_caption("Traffic Flow Simulation")
        self._clock = pygame.time.Clock()

        # Initialize simulation components
        self._engine = SimulationEngine(self._config)
        self._engine.initialize()

        self._car_factory = CarFactory(self._config)
        self._spawner = CarSpawner(self._car_factory, self._config)

        self._scene_renderer = SceneRenderer(self._screen, self._config)
        self._stats_collector = StatisticsCollector(self._config)
        self._ui_renderer = UIRenderer(self._config)

        self._input_handler = InputHandler()
        self._show_stats = True

        self._running = True

    def _handle_input(self) -> None:
        """Handle user input."""
        self._input_handler.process_events()

        if self._input_handler.should_quit:
            self._running = False
        elif self._input_handler.should_toggle_pause:
            self._engine.toggle_pause()
        elif self._input_handler.should_toggle_stats:
            self._show_stats = not self._show_stats
        elif self._input_handler.should_reset:
            self._engine.reset()

        if self._input_handler.green_light_delta != 0:
            self._engine.adjust_green_light_duration(
                self._input_handler.green_light_delta
            )

    def _update(self) -> None:
        """Update simulation."""
        self._engine.update(self._spawner)

    def _render(self) -> None:
        """Render frame."""
        self._scene_renderer.render(self._engine.traffic_lights, self._engine.vehicles)

        if self._show_stats:
            stats = self._stats_collector.get_statistics(
                self._engine.vehicles,
                self._engine.traffic_lights,
                self._engine.frame_count,
            )
            self._ui_renderer.render_stats(self._screen, stats)
            pygame.display.flip()

    def run(self) -> None:
        """Main application loop."""
        while self._running:
            self._handle_input()
            self._update()
            self._render()
            self._clock.tick(self._config.fps)

        pygame.quit()
