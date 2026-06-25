import sqlite3

def init_database():
    # Conectar a la base de datos (si no existe, se creará automáticamente)
    conn = sqlite3.connect('secure_chat.db')
    cursor = conn.cursor()

    # Habilitar el soporte para llaves foráneas en SQLite
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 1. Crear tabla de Usuarios
    print("Creando tabla 'users'...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            public_key TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # 2. Crear tabla de Mensajes
    print("Creando tabla 'messages'...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_id INTEGER NOT NULL,
            receiver_id INTEGER NOT NULL,
            encrypted_content TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            is_read BOOLEAN DEFAULT 0,
            FOREIGN KEY (sender_id) REFERENCES users (id) ON DELETE CASCADE,
            FOREIGN KEY (receiver_id) REFERENCES users (id) ON DELETE CASCADE
        )
    ''')

    # Guardar los cambios y cerrar la conexión
    conn.commit()
    conn.close()
    print("¡Base de datos y tablas creadas exitosamente en 'secure_chat.db'!")

if __name__ == "__main__":
    init_database()
