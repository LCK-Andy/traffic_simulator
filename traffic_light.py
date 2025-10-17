"""Traffic light system implementation."""

from enum import Enum
from typing import Tuple

import pygame

from config import ColorScheme
from interfaces import ITrafficLight


class TrafficLightState(Enum):
    """Traffic light states."""

    RED = 1
    YELLOW = 2
    GREEN = 3


class TrafficLightStateMachine:
    """Manages traffic light state transitions."""

    def __init__(self, red_duration: int, yellow_duration: int, green_duration: int):
        """Initialize the state machine.

        Args:
            red_duration: Duration of red light in frames
            yellow_duration: Duration of yellow light in frames
            green_duration: Duration of green light in frames
        """
        self.red_duration = red_duration
        self.yellow_duration = yellow_duration
        self.green_duration = green_duration
        self.current_state = TrafficLightState.GREEN
        self.timer = green_duration

    def update(self) -> None:
        """Update state machine timer."""
        self.timer -= 1
        if self.timer <= 0:
            self.transition()

    def transition(self) -> None:
        """Transition to next state."""
        transitions = {
            TrafficLightState.GREEN: (TrafficLightState.YELLOW, self.yellow_duration),
            TrafficLightState.YELLOW: (TrafficLightState.RED, self.red_duration),
            TrafficLightState.RED: (TrafficLightState.GREEN, self.green_duration),
        }
        next_state, duration = transitions[self.current_state]
        self.current_state = next_state
        self.timer = duration

    def set_green_duration(self, duration: int) -> None:
        """Update green light duration.

        Args:
            duration: New green light duration (clamped between 30-300)
        """
        self.green_duration = max(30, min(300, duration))


class TrafficLight(ITrafficLight):
    """Traffic light implementation."""

    def __init__(self, x: float, y: float, state_machine: TrafficLightStateMachine):
        """Initialize the traffic light.

        Args:
            x: X position
            y: Y position
            state_machine: State machine managing light transitions
        """
        self._x = x
        self._y = y
        self._state_machine = state_machine

    @property
    def state(self) -> TrafficLightState:
        """Get the current state."""
        return self._state_machine.current_state

    @property
    def position(self) -> Tuple[float, float]:
        """Get the position."""
        return (self._x, self._y)

    @property
    def timer(self) -> int:
        """Get the current timer."""
        return self._state_machine.timer

    def update(self) -> None:
        """Update the traffic light."""
        self._state_machine.update()

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the traffic light on the screen."""
        color = self._get_state_color()
        pygame.draw.circle(screen, color, (int(self._x), int(self._y)), 15)

        state_text = pygame.font.Font(None, 12).render(
            self.state.name, True, ColorScheme.WHITE
        )
        screen.blit(state_text, (self._x - 25, self._y + 25))

    def _get_state_color(self) -> Tuple[int, int, int]:
        """Get color based on current state."""
        state_colors = {
            TrafficLightState.RED: ColorScheme.RED,
            TrafficLightState.YELLOW: ColorScheme.YELLOW,
            TrafficLightState.GREEN: ColorScheme.GREEN,
        }
        return state_colors[self.state]

    def is_red(self) -> bool:
        """Check if the light is red."""
        return self.state == TrafficLightState.RED

    def is_green(self) -> bool:
        """Check if the light is green."""
        return self.state == TrafficLightState.GREEN

    def is_yellow(self) -> bool:
        """Check if the light is yellow."""
        return self.state == TrafficLightState.YELLOW

    def adjust_green_duration(self, delta: int) -> None:
        """Adjust green light duration.

        Args:
            delta: Amount to adjust (positive or negative)
        """
        new_duration = self._state_machine.green_duration + delta
        self._state_machine.set_green_duration(new_duration)
