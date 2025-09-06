import psycopg2
from sqlalchemy import create_engine
import logging
from urllib.parse import quote_plus

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseConnector:
    def __init__(self, config):
        self.config = config['database']

    def get_connection(self):
        return psycopg2.connect(**self.config)

    # def get_engine(self):
    #     conn_str = f"postgresql://{self.config['user']}:{self.config['password']}@{self.config['host']}:{self.config['port']}/{self.config['database']}"
    #     print(f"Connecting to database with connection string: {conn_str}")
    #     return create_engine(conn_str)
    def get_engine(self):
        user     = quote_plus(self.config['user'])
        password = quote_plus(self.config['password'])
        host     = self.config['host']
        port     = self.config['port']
        db       = self.config['database']

        conn_str = f"postgresql://{user}:{password}@{host}:{port}/{db}"
        print(f"Connecting to database with connection string: {conn_str}")
        return create_engine(conn_str)