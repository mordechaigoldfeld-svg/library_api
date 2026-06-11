import mysql.connector



class connect:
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
            
            
