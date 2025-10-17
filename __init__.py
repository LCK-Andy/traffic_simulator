"""Traffic Simulator Package.

A pygame-based traffic simulation demonstrating SOLID principles
and design patterns.
"""

from config import SimulationConfig, ColorScheme
from interfaces import IUpdatable, IDrawable, IVehicle, ITrafficLight
from traffic_light import TrafficLightState, TrafficLightStateMachine, TrafficLight
from behaviors import (
    DrivingBehavior,
    TrafficLightAwareBehavior,
    CollisionAvoidanceBehavior,
    DrivingContext,
)
from vehicle import Car
from rendering import (
    RoadRenderer,
    TrafficLightZoneRenderer,
    SceneRenderer,
    StatisticsCollector,
    UIRenderer,
)
from managers import CarFactory, CarSpawner, InputHandler
from engine import SimulationEngine, TrafficSimulatorApp

__all__ = [
    "SimulationConfig",
    "ColorScheme",
    "IUpdatable",
    "IDrawable",
    "IVehicle",
    "ITrafficLight",
    "TrafficLightState",
    "TrafficLightStateMachine",
    "TrafficLight",
    "DrivingBehavior",
    "TrafficLightAwareBehavior",
    "CollisionAvoidanceBehavior",
    "DrivingContext",
    "Car",
    "RoadRenderer",
    "TrafficLightZoneRenderer",
    "SceneRenderer",
    "StatisticsCollector",
    "UIRenderer",
    "CarFactory",
    "CarSpawner",
    "InputHandler",
    "SimulationEngine",
    "TrafficSimulatorApp",
]
