from log_config import logger
from schemas.book_schema import bookCreate


class repository_books:
    def __init__(self,database:DatabaseManager):
        self.db=database
        
    def get_all_books(self):
        logger.info("connect by darabase")
        logger.info("trying to get all books")
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select * from books;")
        logger.info("success get all")
        return cursor.fetchall()    
    
    
    
    def get_book_by_id(self,id):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select * from books where id = %s;",(id,))
        return cursor.fetchall()
    
    
    
    def create_new_book(self,book_data:bookCreate):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        logger.info("trying to create a new book")
        cursor.execute("insert into books(title,author,genre) values(%s,%s,%s);",(book_data.title,book_data.author,book_data.genre))
        connection.commit()
        return cursor.rowcount
    
 
 
    def update_book(self,book_data:bookCreate,id):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        logger.info(f"trying to update book id:{id}")
        cursor.execute("update books set title=%s ,author=%s, genre=%s where id =%s;",(book_data.title,book_data.author,book_data.genre,id))
        connection.commit()
        return cursor.rowcount
        
        
    def set_avaliable(self,id:int,member_id:int,val):
        connection=self.db.get_connection()
        cursor=connection.cursor(dictionary=True)
        cursor.execute("select is_avaliable from books where id=%s;",(id,))
        result=cursor.fetchall()
        if not result:
            logger.warning(f"Book id:{id} not found in database")
            return {"error": "Book not found"}, 0
        avaliable=bool(result[0]["is_avaliable"])
        
        if val=="borrow":
            if avaliable:
                cursor.execute("update books set is_avaliable=false, borrowed_by_member_id=%s where id =%s;",(member_id,id))
                connection.commit()
                logger.info(f"book id:{id} borrowed by {member_id}")
                return {"success":f" book borrowed{id}"},1
            else:
                logger.warning(f"Book id:{id} borrowed by {member_id}")
                return {"error":"you cannot borrow this book because its  borrowed"},0
        elif val=="return": 
            if not avaliable: 
                cursor.execute("update books set is_avaliable=True, borrowed_by_member_id=%s where id =%s;",(None,id))
                connection.commit()
                logger.info(f"book id:{id} is avaliabe")
                return {"success":f"book: {id} is avaliable"},1
            else:
                logger.warning("the book is not avaliable")
                return {"error":"you cannot return this book because its not borrowed"},0
        return {"error":"invalid action"},0   
    
    
    
    
    
    
    
    
    def count_total_books(self):
        self.db.get_connection()
        cursor=self.db.connection.cursor(dictionary=True)
        cursor.execute("select count(*) as total_books from books;")
        total=cursor.fetchone()
        self.db.disconect()

        return total
    
    
    def count_available_books(self):
        self.db.get_connection()
        cursor=self.db.connection.cursor(dictionary=True)
        cursor.execute("select count(*) as total_avaliables from books where is_avaliable=1;")
        total=cursor.fetchone()
        self.db.disconect()
        
        return total
    
    
    def count_borrowed_books(self):
        self.db.get_connection()
        cursor=self.db.connection.cursor(dictionary=True)
        cursor.execute("select count(*) as borrowed_books from books where is_avaliable=0; ")
        total=cursor.fetchone()
        self.db.disconect()
        return total
    
    
    
    def count_genre(self):
        self.db.get_connection()
        cursor=self.db.connection.cursor(dictionary=True)
        cursor.execute("select genre, count(*) as count from books group by genre;")
        total=cursor.fetchall()
        self.db.disconect()
        return total