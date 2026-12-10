import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="jobscout_db",
        user="postgres",
        password="JScout_2026_Test9!",
        port="5432"
    )



def save_user(user_id, skills, location, experience):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO user_memory (user_id, skills, location, experience)
        VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (user_id, skills, location, experience))

    conn.commit()

    cursor.close()
    conn.close()




def get_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT user_id, skills, location, experience
        FROM user_memory
        WHERE user_id = %s
    """

    cursor.execute(query, (user_id,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user



def update_user(user_id, skills=None, location=None, experience=None):
    conn = get_connection()
    cursor = conn.cursor()

    current_user = get_user(user_id)

    if not current_user:
        return "User not found"

    current_skills = skills if skills is not None else current_user[1]
    current_location = location if location is not None else current_user[2]
    current_experience = experience if experience is not None else current_user[3]

    query = """
    UPDATE user_memory
    SET skills = %s, location = %s, experience = %s
    WHERE user_id = %s
    """

    cursor.execute(
        query,
        (current_skills, current_location, current_experience, user_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return "User information updated successfully"


def user_exists(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT 1
        FROM user_memory
        WHERE user_id = %s
    """

    cursor.execute(query, (user_id,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user is not None
