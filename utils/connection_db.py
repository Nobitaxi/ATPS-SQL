import json

from langchain_community.utilities import SQLDatabase

def connection_db(db_path):
    db = SQLDatabase.from_uri("sqlite:///{}".format(db_path))
    return db



