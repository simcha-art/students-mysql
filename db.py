import mysql.connector
from logs.logger_config import logger

class DB():
    def __init__(self):
        self._conn = self.connection()

        self.connect_to_db()
        self.create_table()

    def connection(self):
        logger.info("initial connection to docker container...")
        return mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "simcha-2020"
        )
    

    
    @property
    def conn(self):
        if not self._conn.is_connected():
            logger.info("reconnect to docker container...")
            self._conn = self.connection()
        return self._conn


    
    def connect_to_db(self):
        with self.conn.cursor() as cursor:
            cursor.execute("CREATE DATABASE IF NOT EXISTS students_db")
            if cursor.warning_count == 0:
                logger.warning("created a new database: students_db")
            cursor.execute("USE students_db")
            logger.info("connected to DB:  students_db")


    def create_table(self):
        with self.conn.cursor() as cursor:
            query = """
            CREATE TABLE IF NOT EXISTS students(
            id INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT NOT NULL,
            course VARCHAR(100) NOT NULL,
            status VARCHAR(20) DEFAULT 'active',
            email VARCHAR(150) UNIQUE
            )
            """
            cursor.execute(query)
            if cursor.warning_count == 0:
                logger.warning("created a new table: students")
            
db_conn = DB()