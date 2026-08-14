import sqlite3


DB_NAME = "memory.db"



def get_connection():

    return sqlite3.connect(DB_NAME)



# 初始化数据库

def init_db():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS messages
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT
        )
        """
    )


    conn.commit()

    conn.close()





# 保存聊天记录

def save_message(role, content):

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO messages
        (role, content)
        VALUES (?,?)
        """,
        (
            role,
            content
        )
    )


    conn.commit()

    conn.close()





# 加载历史记录

def load_history():

    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT role, content
        FROM messages
        ORDER BY id
        """
    )


    rows = cursor.fetchall()


    conn.close()



    messages=[]


    for row in rows:

        messages.append(
            {
                "role":row[0],
                "content":row[1]
            }
        )


    return messages