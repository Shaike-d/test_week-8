import db_book_store as db



def check_discount(discount_percent):
    if type(discount_percent) == int:
        if 0<discount_percent<100:
            return True
        else:
            raise ValueError("discount most be betwein 1-100")
    else:
        raise TypeError("discount most be a number")

def s(book_id,discount_percent):
    try:
        check_discount(discount_percent)
        book = db.draw_book_by_id(book_id)
        print(book)
        sale_price = round(book[3] * (100 - discount_percent) / 100, 2)
        return sale_price
    except Exception as e:
        return f"Error:{e}"