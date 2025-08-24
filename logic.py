import sqlite3
from config import DATABASE

class DB_Manager:
    def __init__(self, database):
        self.database = database # veri tabanının adı
        
    def create_tables(self):
        con = sqlite3.connect(self.database)
        with con:
            con.execute("""CREATE TABLE projects (
    project_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    project_name TEXT NOT NULL,
    description TEXT,
    url TEXT,
    status_id INTEGER,
    FOREIGN KEY(status_id) REFERENCES status(status_id))""")
            con.commit()
    






if __name__ == '__main__':
    manager = DB_Manager(DATABASE)
    manager.create_tables()