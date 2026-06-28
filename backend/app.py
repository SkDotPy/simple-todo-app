from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuration de la base de données
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'root'),
    'database': os.getenv('DB_NAME', 'tododb'),
    'port': int(os.getenv('DB_PORT', 3306))
}

def get_db_connection():
    """Crée une connexion à la base de données"""
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    """Initialise la base de données (crée la table si elle n'existe pas)"""
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        
        # Créer la table si elle n'existe pas
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                completed BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        connection.commit()
        cursor.close()
        connection.close()
        print("✅ Base de données initialisée")
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation de la DB: {e}")

# ============= ROUTES =============

@app.route('/health', methods=['GET'])
def health():
    """Endpoint pour vérifier que le serveur est actif"""
    try:
        connection = get_db_connection()
        connection.close()
        return jsonify({'status': 'ok', 'message': 'Server is running and DB is connected'}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/tasks', methods=['GET'])
def get_tasks():
    """Récupère toutes les tâches"""
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT id, title, completed FROM tasks ORDER BY created_at DESC")
        tasks = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return jsonify({'tasks': tasks}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks', methods=['POST'])
def create_task():
    """Crée une nouvelle tâche"""
    try:
        data = request.get_json()
        
        if not data or not data.get('title'):
            return jsonify({'error': 'Title is required'}), 400
        
        connection = get_db_connection()
        cursor = connection.cursor()
        
        cursor.execute(
            "INSERT INTO tasks (title, completed) VALUES (%s, %s)",
            (data['title'], False)
        )
        
        connection.commit()
        task_id = cursor.lastrowid
        
        cursor.close()
        connection.close()
        
        return jsonify({'id': task_id, 'title': data['title'], 'completed': False}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Supprime une tâche"""
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        
        cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
        connection.commit()
        
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Task deleted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks/<int:task_id>/toggle', methods=['PUT'])
def toggle_task(task_id):
    """Bascule l'état complété d'une tâche"""
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        # Récupérer l'état actuel
        cursor.execute("SELECT completed FROM tasks WHERE id = %s", (task_id,))
        result = cursor.fetchone()
        
        if not result:
            return jsonify({'error': 'Task not found'}), 404
        
        # Basculer l'état
        new_completed = not result['completed']
        cursor.execute(
            "UPDATE tasks SET completed = %s WHERE id = %s",
            (new_completed, task_id)
        )
        connection.commit()
        
        cursor.close()
        connection.close()
        
        return jsonify({'id': task_id, 'completed': new_completed}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============= MAIN =============

if __name__ == '__main__':
    # Initialiser la base de données au démarrage
    init_db()
    
    # Démarrer le serveur Flask
    print("🚀 Démarrage du serveur Flask sur http://0.0.0.0:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)