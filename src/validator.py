"""
Configuration Validation Module
Ensures JSON inputs meet strict type and physical boundary constraints.
"""
import logging

logger = logging.getLogger(f'FORCE.{__name__}')


def validate_config(config: dict) -> bool:
    """
    Validates the configuration dictionary.
    Returns True if valid, False if any constraint is violated.
    """
    logger.info("Starting configuration validation...")

    try:
        # 1. Geometry
        geom = config['geometry']
        if not isinstance(geom['nb_sides'], int) or geom['nb_sides'] < 0:
            logger.error("Geometry Validation Failed: 'nb_sides' must be a non-negative integer.")
            return False

        if not isinstance(geom['trace_spacing'], float) or geom['trace_spacing'] <= 0.0:
            logger.error("Geometry Validation Failed: 'trace_spacing' must be a strictly positive float.")
            return False

        if not isinstance(geom['nb_layers'], int) or geom['nb_layers'] < 1:
            logger.error("Geometry Validation Failed: 'nb_layers' (number of coils layers) must be an integer >= 1.")
            return False

        if not isinstance(geom['copper_thickness'], float) or geom['copper_thickness'] <= 0.0:
            logger.error("Geometry Validation Failed: 'copper_thickness' must be a strictly positive float.")
            return False

        # 2. Electrical
        elec = config['electrical']
        if not isinstance(elec['input_current'], float) or elec['input_current'] <= 0.0:
            logger.error("Electrical Validation Failed: 'input_current' must be a strictly positive float.")
            return False

        # 3. Environment
        env = config['environment']
        if not isinstance(env['ambient_pressure'], float) or env['ambient_pressure'] < 0.0:
            logger.error("Environment Validation Failed: 'ambient_pressure' must be a non-negative float.")
            return False

        chamber_dims = env['chamber_dimensions']
        if not isinstance(chamber_dims, list) or len(chamber_dims) != 3:
            logger.error("Environment Validation Failed: 'chamber_dimensions' must be a list of 3 floats.")
            return False

        outside_temp = env['outside_temp']
        if not isinstance(outside_temp, float) or outside_temp <= 0.0:
            logger.error("Environment Validation Failed: 'outside_temp' must be a strictly positive float.")
            return False

        logger.info("All configuration parameters passed validation.")
        return True

    except KeyError as e:
        logger.critical(f"Critical Error: Missing required configuration section or key: {e}")
        return False