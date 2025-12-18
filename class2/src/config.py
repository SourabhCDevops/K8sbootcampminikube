import os

variable_which_i_wont_use = "this is a variable which i wont use"


class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DB_LINK")
    SQLALCHEMY_TRACK_MODIFICATIONS = False



#### DB_LINK = postgresql://myadmin:Admin123@student-portal.cox22i4awt67.us-east-1.rds.amazonaws.com:5432/postgres