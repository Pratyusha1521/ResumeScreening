from db_connection import get_connection


# ---------------------------------------------------------
# USER QUERIES
# ---------------------------------------------------------
def get_user_by_username(username):
    """Fetch a user by username"""
    conn = get_connection()
    if not conn:
        return None

    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (username,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()
    return user


def create_user(username, email, full_name, password_hash, role):
    """Insert a new user into the database"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        query = """
            INSERT INTO users (username, email, fullname, password_hash, urole)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (username, email, full_name, password_hash, role))
        conn.commit()
        return True
    except Exception as e:
        print("Error creating user:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def get_all_users():
    """Fetch all users"""
    conn = get_connection()
    if not conn:
        return []

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users ORDER BY id ASC")
    users = cursor.fetchall()

    cursor.close()
    conn.close()
    return users


def update_user_role(user_id, new_role):
    """Update a user's role"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        query = "UPDATE users SET urole = %s WHERE id = %s"
        cursor.execute(query, (new_role, user_id))
        conn.commit()
        return True
    except Exception as e:
        print("Error updating role:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def delete_user(user_id):
    """Delete a user"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
        conn.commit()
        return True
    except Exception as e:
        print("Error deleting user:", e)
        return False
    finally:
        cursor.close()
        conn.close()


# ---------------------------------------------------------
# JOB POSTINGS QUERIES
# ---------------------------------------------------------
def create_job_posting(title, description):
    """Insert a new job posting"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        query = """
            INSERT INTO job_postings (title, Jdescription)
            VALUES (%s, %s)
        """
        cursor.execute(query, (title, description))
        conn.commit()
        return True
    except Exception as e:
        print("Error creating job posting:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def get_all_job_postings():
    """Fetch all job postings"""
    conn = get_connection()
    if not conn:
        return []

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM job_postings ORDER BY created_at DESC")
    jobs = cursor.fetchall()

    cursor.close()
    conn.close()
    return jobs


def update_job_posting(job_id, title, description, status):
    """Update a job posting"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        query = """
            UPDATE job_postings
            SET title = %s, Jdescription = %s, Jstatus = %s
            WHERE id = %s
        """
        cursor.execute(query, (title, description, status, job_id))
        conn.commit()
        return True
    except Exception as e:
        print("Error updating job posting:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def delete_job_posting(job_id):
    """Delete a job posting"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM job_postings WHERE id = %s", (job_id,))
        conn.commit()
        return True
    except Exception as e:
        print("Error deleting job posting:", e)
        return False
    finally:
        cursor.close()
        conn.close()


# ---------------------------------------------------------
# SCREENING QUERIES
# ---------------------------------------------------------
def insert_screening(candidate_name, job_id, screened_by, match_score,
                     predicted_category, skills, resume_text):
    """Insert a screening result"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        query = """
            INSERT INTO screenings 
            (candidate_name, job_id, screened_by, match_score, 
             predicted_category, skills, resume_text)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            candidate_name, job_id, screened_by, match_score,
            predicted_category, skills, resume_text
        ))
        conn.commit()
        return True
    except Exception as e:
        print("Error inserting screening:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def get_screening_history():
    """Fetch screening history using the view"""
    conn = get_connection()
    if not conn:
        return []

    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM screening_summary ORDER BY created_at DESC")
    history = cursor.fetchall()

    cursor.close()
    conn.close()
    return history


# ---------------------------------------------------------
# SCREENING NOTES
# ---------------------------------------------------------
def add_screening_note(screening_id, author_id, note):
    """Insert a note for a screening"""
    conn = get_connection()
    if not conn:
        return False

    try:
        cursor = conn.cursor()
        query = """
            INSERT INTO screening_notes (screening_id, author_id, notes)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (screening_id, author_id, note))
        conn.commit()
        return True
    except Exception as e:
        print("Error adding note:", e)
        return False
    finally:
        cursor.close()
        conn.close()


def get_notes_for_screening(screening_id):
    """Fetch notes for a screening"""
    conn = get_connection()
    if not conn:
        return []

    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM screening_notes WHERE screening_id = %s ORDER BY created_at DESC",
        (screening_id,)
    )
    notes = cursor.fetchall()

    cursor.close()
    conn.close()
    return notes
