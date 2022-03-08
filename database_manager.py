import connection


@connection.connection_handler
def add_info_to_database(cursor, info):
    query = """
        INSERT INTO users (username, password) 
        VALUES (%(username)s, %(password)s);
        """
    cursor.execute(query, info)


@connection.connection_handler
def check_info(cursor, info):
    query = """
        SELECT * FROM users
        WHERE username = %(username)s
        """
    cursor.execute(query, info)
    return cursor.fetchone()



