"""Test script to verify bidirectional road functionality."""

import sys
import pygame
from config import SimulationConfig, RoadDirection
from vehicle import Car
from engine import SimulationEngine
from managers import CarFactory


def test_vertical_car_creation():
    """Test creating vertical direction cars."""
    print("Testing vertical car creation...")
    config = SimulationConfig()

    # Create a horizontal car
    horizontal_car = Car(100, 50, 0, config, RoadDirection.HORIZONTAL)
    assert horizontal_car._direction == RoadDirection.HORIZONTAL
    print("✅ Created horizontal car at (100, 50)")

    # Create a vertical car
    vertical_car = Car(100, 50, 0, config, RoadDirection.VERTICAL)
    assert vertical_car._direction == RoadDirection.VERTICAL
    print("✅ Created vertical car at (100, 50)")

    return True


def test_traffic_lights_initialization():
    """Test that both horizontal and vertical traffic lights are created."""
    print("\nTesting traffic light initialization...")
    config = SimulationConfig(enable_vertical_road=True)
    engine = SimulationEngine(config)
    engine.initialize()

    # Count lights by type
    horizontal_lights = []
    vertical_lights = []

    for light in engine.traffic_lights:
        x, y = light.position
        if y < config.window_height // 2:
            horizontal_lights.append(light)
        else:
            vertical_lights.append(light)

    print(f"✅ Created {len(horizontal_lights)} horizontal traffic lights")
    print(f"✅ Created {len(vertical_lights)} vertical traffic lights")
    print(f"   Total lights: {len(engine.traffic_lights)}")

    assert len(horizontal_lights) == 3, (
        f"Expected 3 horizontal lights, got {len(horizontal_lights)}"
    )
    assert len(vertical_lights) == 3, (
        f"Expected 3 vertical lights, got {len(vertical_lights)}"
    )

    return True


def test_car_factory():
    """Test that car factory can create both horizontal and vertical cars."""
    print("\nTesting car factory...")
    config = SimulationConfig()
    factory = CarFactory(config)

    # Create horizontal car
    h_car = factory.create_car(RoadDirection.HORIZONTAL)
    assert h_car._direction == RoadDirection.HORIZONTAL
    assert h_car.position_x < 0  # Should spawn off-screen left
    print(
        f"✅ Horizontal car spawned at ({h_car.position_x:.1f}, {h_car.position_y:.1f})"
    )

    # Create vertical car
    v_car = factory.create_car(RoadDirection.VERTICAL)
    assert v_car._direction == RoadDirection.VERTICAL
    assert v_car.position_y < 0  # Should spawn off-screen top
    print(
        f"✅ Vertical car spawned at ({v_car.position_x:.1f}, {v_car.position_y:.1f})"
    )

    return True


def test_car_movement():
    """Test that cars move in correct directions."""
    print("\nTesting car movement...")
    pygame.init()
    config = SimulationConfig()

    # Create horizontal car
    h_car = Car(100, 50, 0, config, RoadDirection.HORIZONTAL)
    initial_x = h_car.position_x
    h_car._speed = 5
    h_car.update(
        __import__("behaviors").DrivingContext(
            config=config, traffic_lights=[], nearby_vehicles=[]
        )
    )
    assert h_car.position_x > initial_x, "Horizontal car should move in X direction"
    print(f"✅ Horizontal car moved from {initial_x} to {h_car.position_x}")

    # Create vertical car
    v_car = Car(100, 50, 0, config, RoadDirection.VERTICAL)
    initial_y = v_car.position_y
    v_car._speed = 5
    v_car.update(
        __import__("behaviors").DrivingContext(
            config=config, traffic_lights=[], nearby_vehicles=[]
        )
    )
    assert v_car.position_y > initial_y, "Vertical car should move in Y direction"
    print(f"✅ Vertical car moved from {initial_y} to {v_car.position_y}")

    pygame.quit()
    return True


def test_boundary_detection():
    """Test that cars are removed when off-screen."""
    print("\nTesting boundary detection...")
    config = SimulationConfig()

    # Test horizontal car
    h_car = Car(config.window_width + 10, 50, 0, config, RoadDirection.HORIZONTAL)
    assert h_car.is_off_screen(), "Horizontal car beyond window should be off-screen"
    print(f"✅ Horizontal car at x={config.window_width + 10} detected as off-screen")

    # Test vertical car
    v_car = Car(100, config.window_height + 10, 0, config, RoadDirection.VERTICAL)
    assert v_car.is_off_screen(), "Vertical car beyond window should be off-screen"
    print(f"✅ Vertical car at y={config.window_height + 10} detected as off-screen")

    return True


if __name__ == "__main__":
    print("=" * 60)
    print("Testing Bidirectional Road Implementation")
    print("=" * 60)

    try:
        test_vertical_car_creation()
        test_traffic_lights_initialization()
        test_car_factory()
        test_car_movement()
        test_boundary_detection()

        print("\n" + "=" * 60)
        print("✅ All tests passed! Bidirectional road is functional.")
        print("=" * 60)
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback

        traceback.print_exc()
        sys.exit(1)
