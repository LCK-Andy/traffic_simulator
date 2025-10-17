import pygame
import random
import math
from enum import Enum
from dataclasses import dataclass
from typing import List, Tuple
from abc import ABC, abstractmethod

# Initialize Pygame
pygame.init()

# ============================================================================
# CONFIGURATION & CONSTANTS
# ============================================================================

@dataclass
class SimulationConfig:
    """Configuration for the simulation"""
    window_width: int = 1200
    window_height: int = 600
    fps: int = 60
    lane_height: int = 60
    num_lanes: int = 3
    car_width: int = 40
    car_height: int = 25
    max_speed: float = 8
    min_speed: float = 0
    acceleration: float = 0.3
    deceleration: float = 0.5
    spawn_rate: int = 5
    spawn_chance: float = 0.7
    traffic_light_x: float = None
    red_duration: int = 120
    yellow_duration: int = 30
    green_duration: int = 120

    def __post_init__(self):
        if self.traffic_light_x is None:
            self.traffic_light_x = self.window_width // 2
    
    @property
    def road_width(self) -> int:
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


# ============================================================================
# ENUMS
# ============================================================================

class TrafficLightState(Enum):
    RED = 1
    YELLOW = 2
    GREEN = 3


# ============================================================================
# ABSTRACTIONS & INTERFACES
# ============================================================================

class IUpdatable(ABC):
    """Interface for objects that can be updated"""
    @abstractmethod
    def update(self) -> None:
        pass


class IDrawable(ABC):
    """Interface for objects that can be drawn"""
    @abstractmethod
    def draw(self, screen: pygame.Surface) -> None:
        pass


class IVehicle(IUpdatable, IDrawable):
    """Interface for vehicle objects"""
    @property
    @abstractmethod
    def position_x(self) -> float:
        pass
    
    @property
    @abstractmethod
    def position_y(self) -> float:
        pass
    
    @property
    @abstractmethod
    def speed(self) -> float:
        pass
    
    @property
    @abstractmethod
    def lane(self) -> int:
        pass


class ITrafficLight(IUpdatable, IDrawable):
    """Interface for traffic light"""
    @property
    @abstractmethod
    def state(self) -> TrafficLightState:
        pass
    
    @property
    @abstractmethod
    def position(self) -> Tuple[float, float]:
        pass


# ============================================================================
# TRAFFIC LIGHT IMPLEMENTATION
# ============================================================================

class TrafficLightStateMachine:
    """Manages traffic light state transitions"""
    
    def __init__(self, red_duration: int, yellow_duration: int, green_duration: int):
        self.red_duration = red_duration
        self.yellow_duration = yellow_duration
        self.green_duration = green_duration
        self.current_state = TrafficLightState.GREEN
        self.timer = green_duration
    
    def update(self) -> None:
        """Update state machine timer"""
        self.timer -= 1
        if self.timer <= 0:
            self.transition()
    
    def transition(self) -> None:
        """Transition to next state"""
        transitions = {
            TrafficLightState.GREEN: (TrafficLightState.YELLOW, self.yellow_duration),
            TrafficLightState.YELLOW: (TrafficLightState.RED, self.red_duration),
            TrafficLightState.RED: (TrafficLightState.GREEN, self.green_duration),
        }
        next_state, duration = transitions[self.current_state]
        self.current_state = next_state
        self.timer = duration
    
    def set_green_duration(self, duration: int) -> None:
        """Update green light duration"""
        self.green_duration = max(30, min(300, duration))


class TrafficLight(ITrafficLight):
    """Traffic light implementation"""
    
    def __init__(self, x: float, y: float, state_machine: TrafficLightStateMachine):
        self._x = x
        self._y = y
        self._state_machine = state_machine
    
    @property
    def state(self) -> TrafficLightState:
        return self._state_machine.current_state
    
    @property
    def position(self) -> Tuple[float, float]:
        return (self._x, self._y)
    
    @property
    def timer(self) -> int:
        return self._state_machine.timer
    
    def update(self) -> None:
        self._state_machine.update()
    
    def draw(self, screen: pygame.Surface) -> None:
        color = self._get_state_color()
        pygame.draw.circle(screen, color, (int(self._x), int(self._y)), 15)
        
        state_text = pygame.font.Font(None, 12).render(
            self.state.name, True, ColorScheme.WHITE
        )
        screen.blit(state_text, (self._x - 25, self._y + 25))
    
    def _get_state_color(self) -> Tuple[int, int, int]:
        """Get color based on current state"""
        state_colors = {
            TrafficLightState.RED: ColorScheme.RED,
            TrafficLightState.YELLOW: ColorScheme.YELLOW,
            TrafficLightState.GREEN: ColorScheme.GREEN,
        }
        return state_colors[self.state]
    
    def adjust_green_duration(self, delta: int) -> None:
        """Adjust green light duration"""
        new_duration = self._state_machine.green_duration + delta
        self._state_machine.set_green_duration(new_duration)


# ============================================================================
# CAR & DRIVING BEHAVIOR
# ============================================================================

class DrivingBehavior(ABC):
    """Abstract base for driving behavior strategies"""
    
    @abstractmethod
    def calculate_desired_speed(self, car: "Car", context: "DrivingContext") -> float:
        pass


class TrafficLightAwareBehavior(DrivingBehavior):
    """Behavior that responds to traffic lights"""
    
    def __init__(self, light_detection_distance: float = 150):
        self.light_detection_distance = light_detection_distance
    
    def calculate_desired_speed(self, car: "Car", context: "DrivingContext") -> float:
        if not context.traffic_light:
            return context.config.max_speed
        
        light_x = context.traffic_light.position[0]
        distance_to_light = light_x - (car.position_x + context.config.car_width)
        
        if 0 < distance_to_light < self.light_detection_distance:
            if context.traffic_light.state == TrafficLightState.RED:
                return max(0, (distance_to_light / self.light_detection_distance) * 
                          context.config.max_speed * 0.5)
            elif context.traffic_light.state == TrafficLightState.YELLOW:
                return max(0, (distance_to_light / self.light_detection_distance) * 
                          context.config.max_speed * 0.7)
        
        return context.config.max_speed


class CollisionAvoidanceBehavior(DrivingBehavior):
    """Behavior that avoids collisions with other vehicles"""
    
    def __init__(self, min_distance: float = 60):
        self.min_distance = min_distance
    
    def calculate_desired_speed(self, car: "Car", context: "DrivingContext") -> float:
        desired_speed = context.config.max_speed
        
        for other_car in context.nearby_vehicles:
            if other_car.lane == car.lane:
                dx = other_car.position_x - (car.position_x + context.config.car_width)
                if 0 < dx < self.min_distance:
                    desired_speed = min(desired_speed, other_car.speed - 0.5)
        
        return desired_speed


@dataclass
class DrivingContext:
    """Context for driving behaviors"""
    config: SimulationConfig
    traffic_light: "ITrafficLight" = None
    nearby_vehicles: List["IVehicle"] = None
    
    def __post_init__(self):
        if self.nearby_vehicles is None:
            self.nearby_vehicles = []


class Car(IVehicle):
    """Car implementation"""
    
    def __init__(self, x: float, y: float, lane: int, config: SimulationConfig):
        self._x = x
        self._y = y
        self._lane = lane
        self._config = config
        self._speed = random.uniform(3, config.max_speed)
        self._desired_speed = self._speed
        self._color = (random.randint(100, 255), random.randint(100, 255), 
                      random.randint(100, 255))
        self._acceleration = 0
        
        # Driving behaviors
        self._behaviors: List[DrivingBehavior] = [
            TrafficLightAwareBehavior(),
            CollisionAvoidanceBehavior(),
        ]
    
    @property
    def position_x(self) -> float:
        return self._x
    
    @property
    def position_y(self) -> float:
        return self._y
    
    @property
    def speed(self) -> float:
        return self._speed
    
    @property
    def lane(self) -> int:
        return self._lane
    
    def update(self, context: DrivingContext) -> None:
        """Update car physics and behavior"""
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
        
        self._speed = max(self._config.min_speed, 
                         min(self._config.max_speed, 
                             self._speed + self._acceleration))
        self._x += self._speed
    
    def draw(self, screen: pygame.Surface) -> None:
        """Draw car on screen"""
        rect = pygame.Rect(self._x, self._y, 
                          self._config.car_width, self._config.car_height)
        pygame.draw.rect(screen, self._color, rect)
        pygame.draw.rect(screen, ColorScheme.BLACK, rect, 2)
        
        # Draw speed indicator
        speed_text = pygame.font.Font(None, 12).render(
            f"{self._speed:.1f}", True, ColorScheme.BLACK
        )
        screen.blit(speed_text, (self._x + 5, self._y + 5))


# ============================================================================
# ROAD & SCENE RENDERING
# ============================================================================

class RoadRenderer:
    """Renders the road"""
    
    def __init__(self, config: SimulationConfig):
        self._config = config
    
    def draw(self, screen: pygame.Surface) -> None:
        """Draw road lanes"""
        for lane in range(self._config.num_lanes):
            y = lane * self._config.lane_height
            pygame.draw.rect(screen, ColorScheme.LIGHT_GRAY, 
                           (0, y, self._config.window_width, self._config.lane_height))
            
            # Lane dividers
            if lane < self._config.num_lanes - 1:
                pygame.draw.line(screen, ColorScheme.WHITE, 
                               (0, y + self._config.lane_height), 
                               (self._config.window_width, y + self._config.lane_height), 2)


class TrafficLightZoneRenderer:
    """Renders traffic light detection zone"""
    
    def __init__(self, config: SimulationConfig):
        self._config = config
    
    def draw(self, screen: pygame.Surface, traffic_light: ITrafficLight) -> None:
        """Draw traffic light zone"""
        x, _ = traffic_light.position
        pygame.draw.line(screen, ColorScheme.RED, 
                        (x, 0), 
                        (x, self._config.road_width), 2)


class SceneRenderer:
    """Coordinates rendering of all scene elements"""
    
    def __init__(self, screen: pygame.Surface, config: SimulationConfig):
        self._screen = screen
        self._config = config
        self._road_renderer = RoadRenderer(config)
        self._zone_renderer = TrafficLightZoneRenderer(config)
    
    def render(self, traffic_light: ITrafficLight, vehicles: List[IVehicle]) -> None:
        """Render entire scene"""
        self._screen.fill(ColorScheme.GRAY)
        self._road_renderer.draw(self._screen)
        self._zone_renderer.draw(self._screen, traffic_light)
        traffic_light.draw(self._screen)
        
        for vehicle in vehicles:
            vehicle.draw(self._screen)
        
        pygame.display.flip()


# ============================================================================
# UI & STATISTICS
# ============================================================================

class StatisticsCollector:
    """Collects simulation statistics"""
    
    def __init__(self, config: SimulationConfig):
        self._config = config
    
    def get_statistics(self, vehicles: List[Car], 
                       traffic_light: ITrafficLight, frame_count: int) -> List[str]:
        """Get current statistics"""
        avg_speed = sum(v.speed for v in vehicles) / max(1, len(vehicles))
        
        stats = [
            f"Cars: {len(vehicles)}",
            f"Light: {traffic_light.state.name} ({traffic_light.timer})",
            f"Green Duration: {self._config.green_duration}",
            f"Avg Speed: {avg_speed:.2f}",
            "",
            "Controls:",
            "SPACE: Pause/Resume",
            "S: Toggle Stats",
            "UP/DOWN: Adjust Green Light",
            "R: Reset"
        ]
        return stats


class UIRenderer:
    """Renders UI elements"""
    
    def __init__(self, config: SimulationConfig):
        self._config = config
        self._font = pygame.font.Font(None, 20)
    
    def render_stats(self, screen: pygame.Surface, stats: List[str]) -> None:
        """Render statistics on screen"""
        y_offset = 10
        for stat in stats:
            text = self._font.render(stat, True, ColorScheme.WHITE)
            screen.blit(text, (10, y_offset))
            y_offset += 25


# ============================================================================
# CAR SPAWNING & MANAGEMENT
# ============================================================================

class CarFactory:
    """Creates car instances"""
    
    def __init__(self, config: SimulationConfig):
        self._config = config
    
    def create_car(self) -> Car:
        """Create a new car"""
        lane = random.randint(0, self._config.num_lanes - 1)
        y = (lane * self._config.lane_height + 
             (self._config.lane_height - self._config.car_height) // 2)
        return Car(-self._config.car_width, y, lane, self._config)


class CarSpawner:
    """Manages car spawning"""
    
    def __init__(self, factory: CarFactory, config: SimulationConfig):
        self._factory = factory
        self._config = config
        self._spawn_timer = 0
    
    def update(self, vehicles: List[Car]) -> None:
        """Update spawning logic"""
        self._spawn_timer += 1
        if self._spawn_timer >= self._config.spawn_rate:
            if random.random() < self._config.spawn_chance:
                vehicles.append(self._factory.create_car())
            self._spawn_timer = 0


# ============================================================================
# INPUT HANDLING
# ============================================================================

class InputHandler:
    """Handles user input"""
    
    def __init__(self):
        self.should_quit = False
        self.is_paused = False
        self.should_toggle_pause = False
        self.should_toggle_stats = False
        self.should_reset = False
        self.green_light_delta = 0
    
    def process_events(self) -> None:
        """Process pygame events"""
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


# ============================================================================
# SIMULATION ENGINE
# ============================================================================

class SimulationEngine:
    """Core simulation logic"""
    
    def __init__(self, config: SimulationConfig):
        self._config = config
        self._vehicles: List[Car] = []
        self._traffic_light: ITrafficLight = None
        self._paused = False
        self._frame_count = 0
    
    def initialize(self) -> None:
        """Initialize simulation"""
        state_machine = TrafficLightStateMachine(
            self._config.red_duration,
            self._config.yellow_duration,
            self._config.green_duration
        )
        self._traffic_light = TrafficLight(
            self._config.traffic_light_x,
            self._config.road_width + 20,
            state_machine
        )
    
    @property
    def vehicles(self) -> List[Car]:
        return self._vehicles
    
    @property
    def traffic_light(self) -> ITrafficLight:
        return self._traffic_light
    
    @property
    def is_paused(self) -> bool:
        return self._paused
    
    def toggle_pause(self) -> None:
        self._paused = not self._paused
    
    def update(self, spawner: CarSpawner) -> None:
        """Update simulation state"""
        if self._paused:
            return
        
        # Spawn cars
        spawner.update(self._vehicles)
        
        # Update traffic light
        self._traffic_light.update()
        
        # Update vehicles
        context = DrivingContext(
            config=self._config,
            traffic_light=self._traffic_light,
            nearby_vehicles=self._vehicles
        )
        
        for vehicle in self._vehicles[:]:
            vehicle.update(context)
            
            # Remove off-screen vehicles
            if vehicle.position_x > self._config.window_width:
                self._vehicles.remove(vehicle)
        
        self._frame_count += 1
    
    def reset(self) -> None:
        """Reset simulation state"""
        self._vehicles = []
        self._frame_count = 0
        self._paused = False
        
        # Reinitialize traffic light
        self.initialize()
    
    def adjust_green_light_duration(self, delta: int) -> None:
        """Adjust green light duration"""
        if isinstance(self._traffic_light, TrafficLight):
            self._traffic_light.adjust_green_duration(delta)


# ============================================================================
# MAIN APPLICATION
# ============================================================================

class TrafficSimulatorApp:
    """Main application coordinator"""
    
    def __init__(self, config: SimulationConfig = None):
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
        """Handle user input"""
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
        """Update simulation"""
        self._engine.update(self._spawner)
    
    def _render(self) -> None:
        """Render frame"""
        self._scene_renderer.render(
            self._engine.traffic_light,
            self._engine.vehicles
        )
        
        if self._show_stats:
            stats = self._stats_collector.get_statistics(
                self._engine.vehicles,
                self._engine.traffic_light,
                self._engine._frame_count
            )
            self._ui_renderer.render_stats(self._screen, stats)
            pygame.display.flip()
    
    def run(self) -> None:
        """Main application loop"""
        while self._running:
            self._handle_input()
            self._update()
            self._render()
            self._clock.tick(self._config.fps)
        
        pygame.quit()


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    config = SimulationConfig()
    app = TrafficSimulatorApp(config)
    app.run()
