import mysql.connector



class DatabaseManager:
    def __init__(self):
        self.config={"host":"127.0.0.1",
                    "user":"root",
                    "password":"1234",
                    "database":"library_db"}
        self.connection=None
    
        
    def get_connection(self):
        if self.connection:
            return self.connection
            
        self.connection=mysql.connector.connect(**self.config)
        
        return self.connection
    
    
    def disconect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            self.connection=None
    
    
    def is_connect(self):
        return self._connection and self._connection.is_connected()        
            
    
db=DatabaseManager()    
            
class create_tables:
    def __init__(self,db:DatabaseManager):
        self.db=db
    def create_table_members(self):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("create table if not exists members(id int  auto_increment primary key,name varchar(50) not null, email varchar(100) unique not null, is_active boolean default True not null, total_borrows int default 0 not null ); ")
        return "create members"
        
    def create_table_books(self):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("create table if not exists books(id int auto_increment primary key, title varchar(50) not null, author varchar(50) not null, genere enum ('Fiction', 'Non-Fiction', 'Science', 'History', 'Other') not null, is_avaliable boolean default True not null, borrowed_by_member_id int) ; ")
        return "create books"
        
        
a=create_tables(db) 
print(a.create_table_books())       