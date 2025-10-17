"""Main entry point for the Traffic Simulator.

This is a clean entry point that imports and runs the application.
All the core logic and classes are now organized into separate modules.
"""

import pygame
from config import SimulationConfig
from engine import TrafficSimulatorApp

# Initialize Pygame
pygame.init()


def main():
    """Main entry point."""
    config = SimulationConfig()
    app = TrafficSimulatorApp(config)
    app.run()


if __name__ == "__main__":
    main()
