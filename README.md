"# library_api" 
בפניכם מערכת של ניהול ספרייה הכוללת נתונים של הספרים ושל הלקוחות

books:

אפשרוית:

יצירת ספר חדש
הצגת כל הספרים או ספר מסויים
עדכון ספר
השאלת או החזרת ספר



members:

אפשרויות:

יצירת חבר
הצגת כל החברים או חבר מסויים
עדכון חבר
השבתת או הפעלת חבר


reports:

אפשרויות:

דוח כללי
ספרים לפי ג'נר
החבר הכי פעיל





 mysql פקודה להרצת הדוקר:

library_api>docker run --name library  -e MYSQL_ROOT_PASSWORD=1234  -e MYSQL_DATABASE=library_db  -p 3306:3306  -v library_data:/var/lib/mysql  -d mysql:latest




מבנה התקיות:

library-api/
│
│
├── main.py
├── database/
│ ├── db_connection.py
│ ├── book_db.py
│ └── member_db.py
├── routes/
│ ├── book_routes.py
│ ├── member_routes.py
│ └── report_routes.py
├── logs/
│ └── app.log
│
├── README.md
├── requirements.txt
└── .gitignore




מבנה הטבלאות:

טבלת books:

id | title | author | genre | is_avaliable | borrowed_by_member_id |


טבלת members:

id | name | email | is_active | total_borrows |






חוקי המערכת:

יצירת ספר:

משתשמ שולח: title,author,genre
מערכת מעדכנת: is_available=True, borrowed_by=NULL

genre חייב ליהות:  Fiction / Non-Fiction / Science / History / 




יצירת חבר:

משתשמ שולח: name,email
מערכת מעדכנת:=active_is,total_borrows=0

email: חייב ליהות ייחודי

חבר לא פעיל לא יכול להשאיל ספר
אי אפשר להשאיל ספר שכבר מושעל 
חבר לא יכול להחזיק יותר מ3- ספרים בו-זמנית
ניתן להחזיר ספר רק אם הוא מושאל לאותו חבר שמחזיר אותו


endpoints:

Books:

1. POST /books -> יצירת ספר חדש

2. GET /books ->  מחזירה רשימת כל הספרים

3. GET /books/{id} -> מחזירה ספר אחד לפי id

4. PUT /books/{id} -> מעדכן שדות שנשלחו

5. PATCH/books/{id}/borrow/{member_id} -> השאלת ספר

6. PATCH/books/{id}/return/{member_id} -> החזרת ספר


Members:

7. POST/members -> יצירת חבר

8. GET/ members -> רשימת כל החברים

9. GET/members/{id} -> מחזיר חבר לפי id

10. PUT/members/{id} -> עדכון חבר

11. PATCH/members/{id}/desactivate -> השבתת חבר

12. PATCH/members/{id}/activate -> הפעלת חבר


Reports:


13. GET/reports/sumary -> דוח כללי

14. GET/reports/books-by-genre -> ספרים לפי זאנר

15. GET/reports/top-member -> החבר הכי פעיל




זרימת המערכת:

POST:
(book,member)

המשתמש שולח בקשה לשרת עם  body :
המערכת בודקת , במידה והbody תקין המערכת מוסיפה ל database:


GET:
(book,member)
המשתמש שולח בקשה לשרת:
השרת מחזיר רשימת ספרים/חברים



GET/{id}:
(book,member)
המשתמש שולח בקשה לשרת עם id
המערכת מחזירה ספר/חבר בהתאם ל id במידה וקיים


PUT:
(book,member)
המשתמש שולח בקשה לשרת עם id  ו  data
המערכת מעדכנת לפי ה id



PATCH:
(book)
המשתמש שולח בקשה להשאלת ספר
המערכת מעדכנת מי שאל את הספר 





PATCH:
(book)
המשתמש שולח בקשה להחזרת ספר
המערכת מעדכנת שהספר הוחזר/זמין 


PATCH:
(member)
המשתמש שולח בקשה להשבית משתמש לפי id
המערכת מעדכנת שהחבר לא פעיל



PATCH:
(member)
המשתמש שולח בקשה להפעיל משתמש לפי id
המערכת מעדכנת שהחבר  פעיל




ספריות הנדרשות להרצת הפרוייקט:

fastapi,FastAPI,APIRouter,HTTPExcepcion
uvicorn
