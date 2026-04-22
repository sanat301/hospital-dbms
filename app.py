from flask import Flask, request, render_template, redirect
import mysql.connector

app = Flask(__name__)

# ------------------ DATABASE CONNECTION ------------------
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="sanat",
    password="password123",
    database="hospital_db"
)

cursor = conn.cursor()


# ------------------ HOME ------------------
@app.route('/')
def index():
    return render_template('index.html')


# ------------------ ADD PATIENT PAGE ------------------
@app.route('/add_patient_page')
def add_patient_page():
    return render_template('add_patient.html')


# ------------------ INSERT PATIENT ------------------
@app.route('/add_patient', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']

    query = "INSERT INTO patients (name, age, gender) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, age, gender))
    conn.commit()

    return f"Patient added! ID: {cursor.lastrowid}"


# ------------------ VIEW PATIENTS ------------------
@app.route('/patients')
def view_patients():
    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()
    return render_template('view_patients.html', patients=data)


# ------------------ DELETE PATIENT ------------------
@app.route('/delete_patient/<int:id>')
def delete_patient(id):
    cursor.execute("DELETE FROM patients WHERE patient_id = %s", (id,))
    conn.commit()
    return redirect('/patients')


# ------------------ SEARCH ------------------
@app.route('/search', methods=['GET'])
def search():
    name = request.args.get('name')

    query = "SELECT * FROM patients WHERE name LIKE %s"
    cursor.execute(query, ('%' + name + '%',))
    data = cursor.fetchall()

    return render_template('view_patients.html', patients=data)


# ------------------ UPDATE PATIENT ------------------
@app.route('/update_patient', methods=['POST'])
def update_patient():
    patient_id = request.form['id']
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']

    query = """
    UPDATE patients 
    SET name=%s, age=%s, gender=%s 
    WHERE patient_id=%s
    """

    cursor.execute(query, (name, age, gender, patient_id))
    conn.commit()

    return redirect('/patients')


# ------------------ AGGREGATION ------------------
@app.route('/stats')
def stats():
    cursor.execute("""
        SELECT gender, COUNT(*) 
        FROM patients 
        GROUP BY gender
        HAVING COUNT(*) > 0
    """)
    data = cursor.fetchall()

    return render_template('stats.html', stats=data)


# ------------------ RUN APP ------------------
if __name__ == '__main__':
    app.run(debug=True)
