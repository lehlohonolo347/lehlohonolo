from flask import Flask, render_template, request, redirect, session
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)
app.secret_key = "1234"   # <-- REQUIRED for session

users = []


@app.route('/')
def home():
    return render_template('index.html')


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        users.append({
            "name": name,
            "email": email,
            "password": password
        })

        return redirect('/login')

    return render_template('register.html')


# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        for u in users:
            if u['email'] == email and u['password'] == password:
                session['user'] = email
                return redirect('/dashboard')

        return "Invalid credentials"

    return render_template('login.html')


# ---------------- GRAPHS ----------------
def generate_graphs():
    df = pd.read_csv("App_data.csv")

    df['total_kwh'] = df[['Year1_kWh','Year2_kWh','Year3_kWh','Year4_kWh','Year5_kWh']].sum(axis=1)
    df['total_co2'] = df[['Year1_CO2e','Year2_CO2e','Year3_CO2e','Year4_CO2e','Year5_CO2e']].sum(axis=1)

    avg = df[['Year1_kWh','Year2_kWh','Year3_kWh','Year4_kWh','Year5_kWh']].mean()

    plt.figure()
    avg.plot(marker='o')
    plt.title("Electricity Trend")
    plt.savefig("static/trend.png")
    plt.close()

    plt.figure()
    plt.scatter(df['total_kwh'], df['total_co2'])
    plt.xlabel("kWh")
    plt.ylabel("CO2")
    plt.savefig("static/scatter.png")
    plt.close()


# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')

    generate_graphs()
    return render_template('dashboard.html')


if __name__ == "__main__":
    app.run(debug=True)