"""Driving behaviors for vehicles."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from interfaces import IVehicle, ITrafficLight
    from config import SimulationConfig


class DrivingBehavior(ABC):
    """Abstract base for driving behavior strategies."""

    @abstractmethod
    def calculate_desired_speed(
        self, car: "IVehicle", context: "DrivingContext"
    ) -> float:
        """Calculate the desired speed based on this behavior.

        Args:
            car: The car to calculate speed for
            context: The driving context containing environment info

        Returns:
            The desired speed
        """
        pass


class TrafficLightAwareBehavior(DrivingBehavior):
    """Behavior that responds to traffic lights."""

    def __init__(self, light_detection_distance: float = 150):
        """Initialize the behavior.

        Args:
            light_detection_distance: Distance at which to start responding to lights
        """
        self.light_detection_distance = light_detection_distance

    def calculate_desired_speed(
        self, car: "IVehicle", context: "DrivingContext"
    ) -> float:
        """Calculate speed based on traffic light state.

        Finds the nearest traffic light ahead and responds to it.
        Supports both horizontal and vertical vehicles.
        """
        # return max speed if there are no traffic lights
        if not context.traffic_lights:
            return context.config.max_speed

        from config import RoadDirection

        # Get vehicle direction (default to horizontal for backwards compatibility)
        vehicle_direction = getattr(car, "_direction", RoadDirection.HORIZONTAL)

        nearest_light = None
        min_distance = float("inf")

        if vehicle_direction == RoadDirection.HORIZONTAL:
            # For horizontal vehicles: check X position
            car_front_x = car.position_x + context.config.car_width

            for traffic_light in context.traffic_lights:
                light_x, light_y = traffic_light.position

                # Only consider horizontal traffic lights (those from traffic_light_x_list)
                # Horizontal lights have low Y values
                if light_y > context.config.window_height // 2:
                    continue  # Skip vertical lights

                distance_to_light = light_x - car_front_x

                # Only consider lights that are ahead of the car
                if 0 < distance_to_light < min_distance:
                    min_distance = distance_to_light
                    nearest_light = traffic_light
        else:
            # For vertical vehicles: check Y position
            car_front_y = car.position_y + context.config.car_height

            for traffic_light in context.traffic_lights:
                light_x, light_y = traffic_light.position

                # Only consider vertical traffic lights (those from traffic_light_y_list)
                # Vertical lights have high X values
                if light_x <= context.config.window_height // 2:
                    continue  # Skip horizontal lights

                distance_to_light = light_y - car_front_y

                # Only consider lights that are ahead of the car
                if 0 < distance_to_light < min_distance:
                    min_distance = distance_to_light
                    nearest_light = traffic_light

        # If no light ahead or too far away, return max speed
        if nearest_light is None or min_distance >= self.light_detection_distance:
            return context.config.max_speed

        # Apply behavior based on nearest light's state
        if nearest_light.is_red():
            # For red light: proportionally reduce speed based on distance
            # Closer to light = slower speed
            return max(
                0,
                (min_distance / self.light_detection_distance)
                * context.config.max_speed
                * 0.3,
            )
        elif nearest_light.is_yellow():
            # For yellow light: apply moderate reduction
            return max(
                0,
                (min_distance / self.light_detection_distance)
                * context.config.max_speed
                * 0.6,
            )

        return context.config.max_speed


class CollisionAvoidanceBehavior(DrivingBehavior):
    """Behavior that avoids collisions with other vehicles."""

    def __init__(self, min_distance: float = 60):
        """Initialize the behavior.

        Args:
            min_distance: Minimum safe distance from other vehicles
        """
        self.min_distance = min_distance

    def calculate_desired_speed(
        self, car: "IVehicle", context: "DrivingContext"
    ) -> float:
        """Calculate speed based on nearby vehicles."""
        desired_speed = context.config.max_speed

        for other_car in context.nearby_vehicles:
            if other_car.lane == car.lane:
                dx = other_car.position_x - (car.position_x + context.config.car_width)
                if 0 < dx < self.min_distance:
                    desired_speed = min(desired_speed, other_car.speed - 0.5)

        return desired_speed


@dataclass
class DrivingContext:
    """Context for driving behaviors.

    Provides the driving behavior algorithms with information about
    the environment and other agents.
    """

    config: "SimulationConfig"
    traffic_lights: List["ITrafficLight"] = field(default_factory=list)
    nearby_vehicles: List["IVehicle"] = field(default_factory=list)
