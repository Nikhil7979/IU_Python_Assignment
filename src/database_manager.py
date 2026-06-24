
from sqlalchemy import create_engine


class DatabaseManager:
    """
    Creates and manages SQLite database.
    """

    def __init__(self):
        self.engine = create_engine(
    "sqlite:///database/assignment.db"
)

    def save_table(self, dataframe, table_name):
        dataframe.to_sql(
            table_name,
            self.engine,
            if_exists="replace",
            index=False
        )