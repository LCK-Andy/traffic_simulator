"""Management classes for car spawning, factories, and input handling."""

import random
from typing import List, TYPE_CHECKING

import pygame

if TYPE_CHECKING:
    from config import SimulationConfig
    from vehicle import Car


class CarFactory:
    """Creates car instances."""

    def __init__(self, config: "SimulationConfig"):
        """Initialize the car factory.

        Args:
            config: Simulation configuration
        """
        self._config = config

    def create_car(self, direction=None) -> "Car":
        """Create a new car.

        Args:
            direction: Road direction (HORIZONTAL or VERTICAL). Defaults to HORIZONTAL.

        Returns:
            A new Car instance
        """
        from vehicle import Car
        from config import RoadDirection

        if direction is None:
            direction = RoadDirection.HORIZONTAL

        if direction == RoadDirection.HORIZONTAL:
            lane = random.randint(0, self._config.num_lanes - 1)
            y = (
                lane * self._config.lane_height
                + (self._config.lane_height - self._config.car_height) // 2
            )
            return Car(-self._config.car_width, y, lane, self._config, direction)
        else:  # VERTICAL
            lane = random.randint(0, self._config.num_lanes - 1)
            x = (
                lane * self._config.lane_height
                + (self._config.lane_height - self._config.car_height) // 2
            )
            return Car(x, -self._config.car_width, lane, self._config, direction)


class CarSpawner:
    """Manages car spawning."""

    def __init__(self, factory: CarFactory, config: "SimulationConfig"):
        """Initialize the car spawner.

        Args:
            factory: Car factory to create new cars
            config: Simulation configuration
        """
        self._factory = factory
        self._config = config
        self._spawn_timer = 0

    def update(self, vehicles: List["Car"]) -> None:
        """Update spawning logic.

        Args:
            vehicles: List of current vehicles
        """
        from config import RoadDirection

        self._spawn_timer += 1
        if self._spawn_timer >= self._config.spawn_rate:
            if random.random() < self._config.spawn_chance:
                # Spawn horizontal car
                vehicles.append(self._factory.create_car(RoadDirection.HORIZONTAL))

            # Spawn vertical car if enabled
            if (
                self._config.enable_vertical_road
                and random.random() < self._config.spawn_chance
            ):
                vehicles.append(self._factory.create_car(RoadDirection.VERTICAL))

            self._spawn_timer = 0


class InputHandler:
    """Handles user input."""

    def __init__(self):
        """Initialize the input handler."""
        self.should_quit = False
        self.is_paused = False
        self.should_toggle_pause = False
        self.should_toggle_stats = False
        self.should_reset = False
        self.green_light_delta = 0

    def process_events(self) -> None:
        """Process pygame events."""
        self.should_toggle_pause = False
        self.should_toggle_stats = False
        self.should_reset = False
        self.green_light_delta = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.should_quit = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.should_toggle_pause = True
                elif event.key == pygame.K_s:
                    self.should_toggle_stats = True
                elif event.key == pygame.K_r:
                    self.should_reset = True
                elif event.key == pygame.K_UP:
                    self.green_light_delta = 10
                elif event.key == pygame.K_DOWN:
                    self.green_light_delta = -10
