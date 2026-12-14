import mysql.connector

def start_db():
    create_new_table()
    if len(drawn_books(None)) ==0:
        full_table_books()
    return 


def create_new_table():
    masage = """CREATE TABLE IF NOT EXISTS books(
id int AUTO_INCREMENT PRIMARY KEY , 
title VARCHAR(100) NOT NULL ,
author VARCHAR(100) NOT NULL,
price FLOAT NOT NULL,
stock INT NOT NULL,
category VARCHAR(100) NOT NULL
);"""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(masage)
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            connection.commit()
            cursor.close()
            

def full_table_books():
    masage = """INSERT INTO books (title,author,price,stock,category)
VALUES ("book1","author1",32,24,"category1"),
("book2","author2",34,154,"category2"),
("book3","author2",23,13,"category1"),
("book4","author3",1,32,"category2"),
("book5","author33",41,332,"category3")
;"""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(masage)
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            connection.commit()
            cursor.close()


def drawn_books(category):
    connection = get_connection()
    masage = "SELECT * FROM books" if category == None else "SELECT * FROM books WHERE category = %s "
    value = (category,)
    try:
        cursor = connection.cursor()
        cursor.execute(masage,value) if category != None else cursor.execute(masage)
        return cursor.fetchall()
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            cursor.close()


def draw_book_by_id(book_id):
    connection = get_connection()
    masage = "SELECT * FROM books WHERE id = %s"
    value = (book_id,)
    try:
        cursor = connection.cursor()
        cursor.execute(masage,value)
        return cursor.fetchone()
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            cursor.close()


def get_connection():
    connection = mysql.connector.connect(
    host="localhost",
    user="root",
    port=3306,
    password="kodkod",
    database="school"
    )
    return connection


def add_book(book):
    masage = "INSERT INTO books (title,author,price,stock,category) VALUES (%s,%s,%s,%s,%s)"
    values = (book.title,book.author,book.price,book.stock,book.category)
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(masage,values)
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            connection.commit()
            cursor.close


def update_book_by_id(book_id,book):
    masage = "UPDATE books SET title=%s,author=%s,price=%s,stock=%s,category=%s WHERE id = %s;"  
    values = (book.title,book.author,book.price,book.stock,book.category,book_id)
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(masage,values)
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            connection.commit()
            cursor.close()


def delete_book_by_id(book_id):
    masage = "DELETE FROM books WHERE id = %s"
    value = (book_id,)
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(masage,value)
        connection.commit()
    except Exception as e:
        return f"Error: {e}"
    finally:
        if cursor:
            connection.commit()
            cursor.close()



