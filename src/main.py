"""
INPUTS:
shape:int - numer of angles (0 - circle, 3 - triangle, 4 - square...).
trace_spacing:float - Distance between adjacent traces [mm].
board_dimensions:tuple[float, float, float] - Bounding box of the PCB [width, length, thickness] in [mm].
is_chamfer:bool - Should the edges of the final PCB be chamfered?
input_current:float - Input current of the PCB [A].
nb_layers:int - Number of active conductive layers.
board_material:str - Material of the substrate (e.g., 'FR-4', 'Kapton', 'Rogers').
copper_thickness:float - Total copper thickness for coils.
ambient_pressure:float - Ambient pressure inside vacumm chamber [Pa].
outside_temperature:float - Temperature outside vacumm chamber [K].
chamber_dimensions:tuple[float, float, float] - [width/diameter, length, height] of the test chamber [mm].
If the 3rd element is 0 or missing, the chamber is treated as a cylinder.
"""

import json
import sys
from logger import setup_logger
import validator

logger = setup_logger()

def load_config(filepath: str) -> dict:
    """Load configuration from JSON file"""
    logger.info(f"Loading configuration file: {filepath}")
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            config = json.load(file)
            logger.debug("Configuration file decoded successfully.")
            return config
    except FileNotFoundError:
        logger.error(f"Error: Configuration file '{filepath}' not found.")
        sys.exit(1)
    except json.JSONDecodeError:
        logger.error(f"Error: Invalid JSON in file '{filepath}'.")
        sys.exit(1)


if __name__ == "__main__":
    logger.info("Initializing FORCE environment.")
    config = load_config("../config.json")
    logger.debug("Starting optimization with configuration:")
    for key, value in config.items():
        logger.debug("  %s: %s", key, value)

    if not validator.validate_config(config):
        logger.critical("Configuration validation failed.")
        sys.exit(1)
