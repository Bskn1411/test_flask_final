import sqlite3
from mysql import auther

name='bskn'
connetion = sqlite3.Connection('mydatabase.db')
cursor = connetion.cursor()
data = cursor.execute(f''' 
                            select USER_EMAIL from DATA_SET where  USER_NAME='{name}';
                            ''').fetchall()[0][0]
# data = cursor.execute(''' 
#                             select * from DATA_SET ;
#                             ''').fetchall()
# print(data[0][0])

# print(''.join(list("1"+"6"+"7"+"8"+"9"+"4")))
# print(data)
# val = auther(name)
print('346584'=='346584')