"""Vehicle (Car) implementation."""

import random
from typing import List, TYPE_CHECKING, Optional

import pygame

from config import ColorScheme, RoadDirection
from interfaces import IVehicle
from behaviors import (
    DrivingBehavior,
    TrafficLightAwareBehavior,
    CollisionAvoidanceBehavior,
    DrivingContext,
)

if TYPE_CHECKING:
    from config import SimulationConfig


class Car(IVehicle):
    """Car implementation supporting horizontal and vertical movement."""

    def __init__(
        self, x: float, y: float, lane: int, config: "SimulationConfig", direction=None
    ):
        """Initialize a car.

        Args:
            x: X position
            y: Y position
            lane: Lane number
            config: Simulation configuration
            direction: Road direction (HORIZONTAL or VERTICAL). Defaults to HORIZONTAL.
        """
        self._x = x
        self._y = y
        self._lane = lane
        self._config = config
        self._direction = direction or RoadDirection.HORIZONTAL
        self._speed = random.uniform(3, config.max_speed)
        self._desired_speed = self._speed
        self._color = (
            random.randint(100, 255),
            random.randint(100, 255),
            random.randint(100, 255),
        )
        self._acceleration = 0.0

        # Driving behaviors
        self._behaviors: List[DrivingBehavior] = [
            TrafficLightAwareBehavior(),
            CollisionAvoidanceBehavior(),
        ]

    @property
    def position_x(self) -> float:
        """Get X position."""
        return self._x

    @property
    def position_y(self) -> float:
        """Get Y position."""
        return self._y

    @property
    def speed(self) -> float:
        """Get current speed."""
        return self._speed

    @property
    def lane(self) -> int:
        """Get lane number."""
        return self._lane

    @property
    def position(self) -> tuple:
        """Get (x, y) position tuple."""
        return (self._x, self._y)

    @property
    def velocity(self) -> float:
        """Get velocity (alias for speed)."""
        return self._speed

    @property
    def width(self) -> int:
        """Get car width."""
        return self._config.car_width

    @property
    def height(self) -> int:
        """Get car height."""
        return self._config.car_height

    def update(self, context: DrivingContext) -> None:
        """Update car physics and behavior.

        Args:
            context: Driving context with environment information
        """
        # Calculate desired speed from all behaviors
        self._desired_speed = self._config.max_speed
        for behavior in self._behaviors:
            behavior_speed = behavior.calculate_desired_speed(self, context)
            self._desired_speed = min(self._desired_speed, behavior_speed)

        # Update speed with acceleration/deceleration
        if self._speed < self._desired_speed:
            self._acceleration = self._config.acceleration
        else:
            self._acceleration = -self._config.deceleration

        self._speed = max(
            self._config.min_speed,
            min(self._config.max_speed, self._speed + self._acceleration),
        )

        # Update position based on direction
        if self._direction == RoadDirection.HORIZONTAL:
            self._x += self._speed
        else:  # VERTICAL
            self._y += self._speed

    def draw(self, screen: pygame.Surface) -> None:
        """Draw car on screen."""
        if self._direction == RoadDirection.HORIZONTAL:
            # Horizontal car: normal orientation
            rect = pygame.Rect(
                self._x, self._y, self._config.car_width, self._config.car_height
            )
        else:
            # Vertical car: swap width and height (rotated 90 degrees)
            rect = pygame.Rect(
                self._x, self._y, self._config.car_height, self._config.car_width
            )

        pygame.draw.rect(screen, self._color, rect)
        pygame.draw.rect(screen, ColorScheme.BLACK, rect, 2)

        # Draw speed indicator
        speed_text = pygame.font.Font(None, 12).render(
            f"{self._speed:.1f}", True, ColorScheme.BLACK
        )
        screen.blit(speed_text, (self._x + 5, self._y + 5))

    def accelerate(self) -> None:
        """Accelerate the vehicle."""
        if self._speed < self._config.max_speed:
            self._speed += self._config.acceleration

    def decelerate(self) -> None:
        """Decelerate the vehicle."""
        if self._speed > self._config.min_speed:
            self._speed -= self._config.deceleration

    def change_lane(self, direction: int) -> None:
        """Change lane.

        Args:
            direction: 1 for lane up, -1 for lane down
        """
        new_lane = self._lane + direction
        if 0 <= new_lane < self._config.num_lanes:
            self._lane = new_lane
            self._y = new_lane * self._config.lane_height

    def is_off_screen(self) -> bool:
        """Check if the vehicle has left the screen."""
        if self._direction == RoadDirection.HORIZONTAL:
            return self._x > self._config.window_width
        else:  # VERTICAL
            return self._y > self._config.window_height
