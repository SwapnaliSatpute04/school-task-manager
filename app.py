from flask import Flask, request, redirect, render_template
from flask_mysqldb import MySQL
import MySQLdb 


app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '2002'
app.config['MYSQL_DB'] = 'task_db'

mysql = MySQL(app)

@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM tasks")
    tasks = cur.fetchall()
    cur.close()
    return render_template('index.html', tasks = tasks)

@app.route('/add',methods=['POST'])
def add_task():
    task = request.form['task']
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO tasks(task, done) VALUES(%s, %s)", (task, False))
    mysql.connection.commit()
    cur.close()
    return redirect('/')

@app.route('/done/<int:id>')
def mark_done(id):
    conn = mysql.connection
    try:
        conn.ping(True)  # reconnect if lost
        cur = conn.cursor()
        cur.execute("UPDATE tasks SET done = 1 WHERE id = %s", (id,))
        conn.commit()
        cur.close()
    except MySQLdb.OperationalError as e:
        # handle/log error
        print("OperationalError:", e)
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_task(id):
    conn = mysql.connection
    try:
        conn.ping(True)  # reconnect if disconnected
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id = %s", (id,))
        conn.commit()
        cur.close()
    except MySQLdb.OperationalError as e:
        # Optional: log or handle connection errors
        print("OperationalError:", e)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)

