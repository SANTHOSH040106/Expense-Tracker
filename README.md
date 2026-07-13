# 💰 Expense Tracker

A full-stack web application built with **Flask** to track daily expenses, set monthly budgets, and visualize spending patterns through interactive charts.

## 📌 Features

- 🔐 User authentication (Signup / Login / Logout)
- ➕ Add, view, and delete expenses
- 🏷️ Categorize expenses (Food, Travel, Shopping, Bills, Other)
- 💵 Set a monthly budget with automatic overspending alerts
- 📊 Visual breakdown of expenses by category (pie chart via Chart.js)
- 📅 Monthly spending summary
- 🗄️ Persistent storage using SQLite

## 🛠️ Tech Stack

**Backend:**
- Python
- Flask
- Flask-SQLAlchemy (ORM)
- Flask-Login (authentication)
- Werkzeug (password hashing)

**Frontend:**
- HTML5, CSS3
- Jinja2 templating
- Chart.js (data visualization)

**Database:**
- SQLite

## 📂 Project Structure

```
expense_tracker/
├── app.py                 # Main Flask application & routes
├── models.py               # Database models (User, Expense)
├── requirements.txt        # Python dependencies
├── static/
│   └── style.css           # Stylesheet
├── templates/
│   ├── base.html            # Base layout
│   ├── login.html           # Login page
│   ├── signup.html          # Signup page
│   └── dashboard.html       # Main dashboard
└── instance/
    └── expenses.db          # SQLite database (auto-generated)
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher installed

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/SANTHOSH040106/Expense-Tracker.git
   cd Expense-Tracker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   Windows:
   ```bash
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

## 📸 Screenshots

*(Add screenshots of your dashboard, login page, and charts here)*

## 🎯 How It Works

1. Sign up for a new account
2. Log in to access your personal dashboard
3. Set a monthly budget
4. Add expenses with title, amount, and category
5. Track spending against your budget with real-time alerts
6. View category-wise spending distribution on the pie chart

## 🔮 Future Improvements

- [ ] CSV/Excel export of expense history
- [ ] Date range filtering
- [ ] Recurring expense support
- [ ] Multi-currency support
- [ ] Dark mode toggle

## 👤 Author

**Santhosh**
GitHub: [@SANTHOSH040106](https://github.com/SANTHOSH040106)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
