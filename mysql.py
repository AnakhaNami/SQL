import pymysql
conn=pymysql.connect(
    host='localhost',
    user='root',
    password='Anakha@!Bella',
    database='company'
)
cur=conn.cursor()
#sql="create table employee(id int primary key,name varchar(20))"
#sql="insert into employee values(01,'Abhijith')"
#sql="insert into employee values(02,'Akhila')"
sql="select * from employee"
cur.execute(sql)
#row=cur.fetchall()
#print(row)
#for i in row:
    #print(i)
    #print(i[0],i[1])
#row=cur.fetchone()
#print(row)
#print(row[0],row[1])
row=cur.fetchmany(2)
print(row)

conn.commit()
conn.close()