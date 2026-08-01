import yaml
from app.common.context import PlatformContext

def create_schemas(platform_context: PlatformContext, config_path: str):
    """
    Create schemas in Databricks using a YAML configuration file.

    Args:
        platform_context: (PlatformContext object) to access the Databricks environment
        config_path (str): Path to the YAML config file
    """

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    
    platform_context.logger.info(config)

    schemas = config.get("schemas", [])

    for schema in schemas:
        name = schema["name"]
        comment = schema.get("comment", "")

        comment = comment.replace("'", " ").strip()

        platform_context.logger.info(f"Creating schema: {name}")

        platform_context.spark.sql(
            f"""
            CREATE SCHEMA IF NOT EXISTS autism_data_platform.{name}
            COMMENT '{comment}'
        """
        )

    platform_context.logger.info("All schemas created successfully.")


