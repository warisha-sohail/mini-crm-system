from flask import Flask, render_template, request, redirect
import mysql.connector

# Initialize Flask app
app = Flask(__name__)

# Connect to MySQL database
db = mysql.connector.connect(
    host="localhost",
    user="crmuser",
    password="Warishas@06",  # <-- Replace with your MySQL password
    database="crm_db"
)

# Home page: list all customers
@app.route('/')
def index():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()
    cursor.close()
    return render_template('index.html', customers=customers)

# Add customer page
@app.route('/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        company = request.form['company']
        status = request.form['status']

        # Insert into database
        cursor = db.cursor()
        sql = "INSERT INTO customers (name, email, phone, company, status) VALUES (%s, %s, %s, %s, %s)"
        values = (name, email, phone, company, status)
        cursor.execute(sql, values)
        db.commit()
        cursor.close()
        return redirect('/')
    
    return render_template('add_customer.html')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)


