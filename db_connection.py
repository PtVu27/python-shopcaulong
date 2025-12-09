import mysql.connector

def connect_to_mysql():
    """Ket noi den MySQL database pyshop"""
    try:
        # Cau hinh ket noi
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123456",
            database="pyshop"
        )
        
        if connection.is_connected():
            db_info = connection.server_info
            print(f"[OK] Ket noi MySQL thanh cong!")
            print(f"[INFO] Phien ban MySQL Server: {db_info}")
            
            # Lay thong tin database
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            db_name = cursor.fetchone()
            print(f"[DB] Dang ket noi den database: {db_name[0]}")
            
            return connection
            
    except mysql.connector.Error as error:
        print(f"[ERROR] Loi ket noi MySQL: {error}")
        return None

def close_connection(connection):
    """Dong ket noi MySQL"""
    if connection and connection.is_connected():
        connection.close()
        print("[OK] Da dong ket noi MySQL")

# Test ket noi
if __name__ == "__main__":
    conn = connect_to_mysql()
    if conn:
        # Thuc hien cac thao tac voi database o day
        close_connection(conn)
