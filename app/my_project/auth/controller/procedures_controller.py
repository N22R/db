from flask import Blueprint, jsonify, request
import mysql.connector

# Простий Blueprint, без префіксу
discord_bp = Blueprint("discord", __name__)

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="nazar_melnyk",
        database="discord"
    )

# ---------------------- Вставка в довільну таблицю ----------------------
@discord_bp.route('/insert-into-table', methods=['POST'])
def insert_into_table():
    try:
        data = request.json
        table = data['table']
        columns = data['columns']
        values = data['values']

        placeholders = ", ".join(["%s"] * len(values))
        cols = ", ".join(columns)
        sql = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql, values)
        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": f"Row inserted into {table} successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------- Зв'язок М:М між User і Role ----------------------
@discord_bp.route('/link-user-role', methods=['POST'])
def link_user_role():
    try:
        data = request.json
        username = data['username']
        role_name = data['role_name']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.callproc('sp_link_user_role_by_names', [username, role_name])
        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "User linked with role successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------- Вставка 10 рядків у Users ----------------------
@discord_bp.route('/insert-10-rows', methods=['POST'])
def insert_10_rows():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.callproc('sp_insert_nonames')
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "10 rows inserted into Users successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------- Статистика по колонці (Max/Min/Sum/Avg) ----------------------
@discord_bp.route('/column-stat', methods=['GET'])
def column_stat():
    try:
        table = request.args.get('table')
        column = request.args.get('column')
        mode = request.args.get('mode', '').upper()

        if not all([table, column, mode]):
            return jsonify({"error": "Missing query parameters"}), 400

        conn = get_connection()
        cursor = conn.cursor()
        sql = f"SELECT {mode}({column}) FROM {table}"
        cursor.execute(sql)
        result = cursor.fetchone()[0]

        cursor.close()
        conn.close()
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------- Старі процедури (user-stats) ----------------------
@discord_bp.route('/user-stats', methods=['GET'])
def get_user_stats():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.callproc('sp_get_user_stats')

        result = None
        for res in cursor.stored_results():
            result = res.fetchall()

        cursor.close()
        conn.close()

        if result:
            stats = {
                'max_id': float(result[0][0]),
                'min_id': float(result[0][1]),
                'avg_id': float(result[0][2]),
                'sum_id': float(result[0][3])
            }
            return jsonify(stats)

        return jsonify({'error': 'No stats found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@discord_bp.route('/create-random-tables', methods=['POST'])
def create_random_tables():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.callproc('sp_create_random_tables')
        conn.commit()

        result = None
        for res in cursor.stored_results():
            result = res.fetchall()

        cursor.close()
        conn.close()

        return jsonify({"created_tables": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
