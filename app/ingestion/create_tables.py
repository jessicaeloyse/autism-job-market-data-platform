from pathlib import Path
from app.common.context import PlatformContext


def create_tables(platform_context: PlatformContext, ddl_path: str = None):
    """
    Create tables by executing .sql DDL files found under app/ingestion/ddl.

    Convention: app/ingestion/ddl/<layer>/<table_name>.sql
    The layer (bronze, silver, gold) is inferred from the subfolder name,
    and the table name from the file name. No YAML/inventory is used —
    the folder structure itself is the source of truth for what exists.

    Args:
        platform_context: PlatformContext object containing the SparkSession and Logger
        ddl_path (str, optional): Path to the ddl root folder. Defaults to
            the "ddl" folder next to this script (app/ingestion/ddl).
    """
    root = Path(ddl_path) if ddl_path else Path.cwd() / "ddl"

    if not root.exists():
        raise ValueError(f"DDL folder not found: {root}")

    sql_files = sorted(root.glob("*/*.sql"))

    if not sql_files:
        platform_context.logger.info(f"No .sql files found under {root}")
        return

    for sql_file in sql_files:
        layer = sql_file.parent.name
        table_name = sql_file.stem

        platform_context.logger.info(f"Creating table: {layer}.{table_name} (from {sql_file})")

        ddl = sql_file.read_text()
        ddl = ddl.replace("{{schema}}", layer).replace(
            "{{catalog}}", "autism_data_platform"
        )

        platform_context.spark.sql(ddl)

        platform_context.logger.info(f"Table {layer}.{table_name} created successfully.")

    platform_context.logger.info("All tables created successfully.")
