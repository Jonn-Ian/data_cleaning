# this is for extracting datas in sql then load it
import mysql.connector
import pandas as pd

# Database Server Connection

conn = mysql.connector.connect{
    host = "localhost" # what kind of hosting the databse is
    database_name = "" # name of the database
    username = "" # username to access the database
    password = "" # password to access the database or leave it as blank if none

}

