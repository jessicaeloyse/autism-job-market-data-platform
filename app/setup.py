import os
import json
from app.schemas.create_schemas import create_schemas
from app.ingestion.create_tables import create_tables
from app.common.context import PlatformContext


def load_config():
    env_path = os.getenv("SCHEMA_CONFIG_PATH")

    if env_path:
        return env_path

    try:
        with open("../configs/local_configs.json", "r") as f:
            config = json.load(f)
            return config["schema_config_path"]
    except Exception:
        raise ValueError(
            "No configuration found. Set SCHEMA_CONFIG_PATH or provide configs/local_config.json"
        )


def run_setup(platform_context: PlatformContext):
    platform_context.logger.info("Starting platform setup...")

    config_path = load_config()

    platform_context.logger.info(f"Using config file: {config_path}")

    create_schemas(platform_context=platform_context, config_path=config_path)
    create_tables(platform_context=platform_context)

    platform_context.logger.info("Platform setup completed successfully.")


if __name__ == "__main__":

    run_setup(platform_context=PlatformContext())
