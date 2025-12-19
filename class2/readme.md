db

db name - student-portal (default - postgres)

username - myadmin
password - Admin123
hostname - endpoint
db port : 5432

https://github.com/akhileshmishrabiz/student-portal.git


db link = postgresql://{user}:{password}@{host}:{port}/{database-name}
         

postgresql://myadmin:Admin123@student-portal.cox22i4awt67.us-east-1.rds.amazonaws.com:5432/postgres



docker build -t 



Temporary Environment Variable
This method sets a variable that is only available in your current terminal session and any child processes it spawns. When you close the terminal, the variable is gone. 

export VARIABLE_NAME=value
 
echo $VARIABLE_NAME

env (give all env variable)


for encode in base64 it will give encoded format
echo "postgresql://{user}:{password}@{host}:{port}/{database-name}" | base64

to decode 

echo "outpout of above command" | base64 --decode



