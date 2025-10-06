import sqlite3
import os
import json

class Database:
    def __init__(self):
        self.db_file = 'app.db'
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_file)
    
    def init_database(self):
        """Initialize the database with sample data"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                password TEXT NOT NULL,
                email TEXT,
                role TEXT DEFAULT 'user',
                api_key TEXT
            )
        ''')
        
        # Create sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                token TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Insert sample data
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            sample_users = [
                ('admin', 'admin123', 'admin@example.com', 'admin', 'api-key-12345'),
                ('john_doe', 'password123', 'john@example.com', 'user', 'api-key-67890'),
                ('jane_smith', 'qwerty', 'jane@example.com', 'user', 'api-key-abcde'),
                ('test_user', 'test', 'test@example.com', 'user', 'api-key-fghij')
            ]
            cursor.executemany(
                'INSERT INTO users (username, password, email, role, api_key) VALUES (?, ?, ?, ?, ?)',
                sample_users
            )
        
        conn.commit()
        conn.close()
    
    def search_users(self, query):
        """VULNERABILITY: SQL Injection - unsanitized query parameter"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Vulnerable SQL query - directly interpolating user input
        sql = f"SELECT id, username, email, role FROM users WHERE username LIKE '%{query}%' OR email LIKE '%{query}%'"
        
        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            conn.close()
            
            return [{'id': r[0], 'username': r[1], 'email': r[2], 'role': r[3]} for r in results]
        except Exception as e:
            conn.close()
            return {'error': str(e)}
    
    def get_user_by_id(self, user_id):
        """VULNERABILITY: SQL Injection - unsanitized user_id"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Vulnerable SQL query
        sql = f"SELECT id, username, email, role, api_key FROM users WHERE id = {user_id}"
        
        try:
            cursor.execute(sql)
            result = cursor.fetchone()
            conn.close()
            
            if result:
                return {
                    'id': result[0],
                    'username': result[1],
                    'email': result[2],
                    'role': result[3],
                    'api_key': result[4]  # VULNERABILITY: Exposing API key
                }
            return None
        except Exception as e:
            conn.close()
            return {'error': str(e)}
    
    def get_all_users(self):
        """Get all users - VULNERABILITY: No authentication/authorization check"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, username, email, role FROM users")
        results = cursor.fetchall()
        conn.close()
        
        return [{'id': r[0], 'username': r[1], 'email': r[2], 'role': r[3]} for r in results]
    
    def create_user(self, username, password):
        """Create a new user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # VULNERABILITY: No input validation
        cursor.execute(
            "INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
            (username, password, f"{username}@example.com")
        )
        
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return user_id
    
    def authenticate_user(self, username, password):
        """VULNERABILITY: Weak authentication logic"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Vulnerable query
        sql = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        cursor.execute(sql)
        result = cursor.fetchone()
        conn.close()
        
        return result is not None
    
    def get_user_sessions(self, user_id):
        """VULNERABILITY: SQL Injection in session lookup"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        sql = f"SELECT * FROM sessions WHERE user_id = {user_id}"
        cursor.execute(sql)
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    def execute_raw_query(self, query):
        """VULNERABILITY: Allows arbitrary SQL execution"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(query)
            results = cursor.fetchall()
            conn.commit()
            conn.close()
            return results
        except Exception as e:
            conn.close()
            return {'error': str(e)}
