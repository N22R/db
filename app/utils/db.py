import mysql.connector
import yaml
import os

config_path = os.path.join(os.path.dirname(__file__), '../config/app.yml')

with open(config_path, 'r', encoding='utf-8') as file:
    config = yaml.safe_load(file)

db_conf = config.get('database', {})

def get_connection():
    return mysql.connector.connect(
        host=db_conf.get('host', 'localhost'),
        user=db_conf.get('user', 'root'),
        password=db_conf.get('password', ''),
        database=db_conf.get('database', 'discord'), 
        port=db_conf.get('port', 3306)              
    )
