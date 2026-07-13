from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Expense
from datetime import datetime
from sqlalchemy import extract

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-this-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ---------- AUTH ROUTES ----------
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if User.query.filter_by(username=username).first():
            flash('Username already exists!')
            return redirect(url_for('signup'))

        hashed_pw = generate_password_hash(password)
        new_user = User(username=username, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()
        flash('Account created! Please log in.')
        return redirect(url_for('login'))

    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid credentials!')

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# ---------- MAIN DASHBOARD ----------
@app.route('/')
@login_required
def dashboard():
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).all()
    total_spent = sum(e.amount for e in expenses)

    # current month spending
    now = datetime.utcnow()
    month_expenses = Expense.query.filter(
        Expense.user_id == current_user.id,
        extract('month', Expense.date) == now.month,
        extract('year', Expense.date) == now.year
    ).all()
    month_total = sum(e.amount for e in month_expenses)

    budget_alert = None
    if current_user.monthly_budget > 0:
        percent = (month_total / current_user.monthly_budget) * 100
        if percent >= 100:
            budget_alert = f"⚠️ You've exceeded your budget! ({percent:.0f}%)"
        elif percent >= 80:
            budget_alert = f"⚠️ You're at {percent:.0f}% of your monthly budget!"

    return render_template('dashboard.html', expenses=expenses,
                           total_spent=total_spent, month_total=month_total,
                           budget=current_user.monthly_budget, alert=budget_alert)

# ---------- EXPENSE CRUD ----------
@app.route('/add', methods=['POST'])
@login_required
def add_expense():
    title = request.form['title']
    amount = float(request.form['amount'])
    category = request.form['category']

    expense = Expense(title=title, amount=amount, category=category, user_id=current_user.id)
    db.session.add(expense)
    db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/delete/<int:id>')
@login_required
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    if expense.user_id == current_user.id:
        db.session.delete(expense)
        db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/set-budget', methods=['POST'])
@login_required
def set_budget():
    current_user.monthly_budget = float(request.form['budget'])
    db.session.commit()
    return redirect(url_for('dashboard'))

# ---------- API FOR CHART ----------
@app.route('/api/category-data')
@login_required
def category_data():
    expenses = Expense.query.filter_by(user_id=current_user.id).all()
    data = {}
    for e in expenses:
        data[e.category] = data.get(e.category, 0) + e.amount
    return jsonify(data)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)