import os

import mysql.connector

BANCO = "tp2_enem"


def conectar(com_banco=True):
    cfg = dict(host=os.getenv("MYSQL_HOST", "127.0.0.1"), user=os.getenv("MYSQL_USER", "root"),
               password=os.getenv("MYSQL_PASSWORD", ""), allow_local_infile=True)
    if com_banco:
        cfg["database"] = BANCO
    return mysql.connector.connect(**cfg)
