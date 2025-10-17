"""Abstract interfaces for the traffic simulator."""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pygame  # pragma: no cover


class IUpdatable(ABC):
    """Interface for objects that can be updated."""

    @abstractmethod
    def update(self, delta_time: float) -> None:
        """Update the object state.

        Args:
            delta_time: Time elapsed since last update in seconds
        """
        pass


class IDrawable(ABC):
    """Interface for objects that can be rendered."""

    @abstractmethod
    def draw(self, surface: "pygame.Surface") -> None:
        """Draw the object on the given surface.

        Args:
            surface: Pygame surface to draw on
        """
        pass


class IVehicle(IUpdatable, IDrawable):
    """Interface for vehicles in the simulation."""

    @property
    @abstractmethod
    def position(self) -> tuple:
        """Get the vehicle's (x, y) position."""
        pass

    @property
    @abstractmethod
    def position_x(self) -> float:
        """Get the vehicle's X position."""
        pass

    @property
    @abstractmethod
    def position_y(self) -> float:
        """Get the vehicle's Y position."""
        pass

    @property
    @abstractmethod
    def velocity(self) -> float:
        """Get the vehicle's current velocity."""
        pass

    @property
    @abstractmethod
    def speed(self) -> float:
        """Get the vehicle's current speed."""
        pass

    @property
    @abstractmethod
    def lane(self) -> int:
        """Get the vehicle's lane number."""
        pass

    @property
    @abstractmethod
    def width(self) -> int:
        """Get the vehicle's width."""
        pass

    @property
    @abstractmethod
    def height(self) -> int:
        """Get the vehicle's height."""
        pass

    @abstractmethod
    def accelerate(self) -> None:
        """Accelerate the vehicle."""
        pass

    @abstractmethod
    def decelerate(self) -> None:
        """Decelerate the vehicle."""
        pass

    @abstractmethod
    def change_lane(self, direction: int) -> None:
        """Change lane.

        Args:
            direction: 1 for lane up, -1 for lane down
        """
        pass

    @abstractmethod
    def is_off_screen(self) -> bool:
        """Check if the vehicle has left the screen."""
        pass


class ITrafficLight(IUpdatable, IDrawable):
    """Interface for traffic lights."""

    @property
    @abstractmethod
    def position(self) -> tuple:
        """Get the traffic light's (x, y) position."""
        pass

    @property
    @abstractmethod
    def state(self) -> str:
        """Get the current state (RED, YELLOW, GREEN)."""
        pass

    @abstractmethod
    def is_red(self) -> bool:
        """Check if the light is red."""
        pass

    @abstractmethod
    def is_green(self) -> bool:
        """Check if the light is green."""
        pass

    @abstractmethod
    def is_yellow(self) -> bool:
        """Check if the light is yellow."""
        pass
