Smart Expense Tracker – Personal Finance Management and Analytics System
About the Project
Smart Expense Tracker is a Python-based personal finance management application developed using Streamlit. It helps users record their daily income and expenses, monitor their financial balance, and understand their spending patterns through interactive charts and analytics.

The application provides a simple interface to manage financial transactions, view transaction history, and analyze monthly and category-wise expenses. It uses CSV files for storing transaction data, making the system simple and easy to maintain.
Features
- Dashboard: Displays total income, total expenses, available balance, and transaction count.
- Add Transaction: Allows users to record income and expenses with date, category, amount, and description.
- Input Validation: Validates transaction details and prevents invalid amounts.
- Transaction History: Displays previously recorded financial transactions.
- Search and Filter: Helps users find transactions using descriptions and categories.
- Financial Analytics: Provides monthly and category-wise spending analysis.
- Interactive Charts: Uses visualizations to understand financial patterns.
- CSV Storage: Saves transaction records locally.
- CSV Download: Allows users to download transaction history.
Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- CSV
- HTML and CSS
- Visual Studio Code
- Project Structure
- Smart-Expense-Tracker/
│
├── app.py
├── modules/
│   ├── database.py
│   ├── analytics.py
│   └── validation.py
│
├── utils/
│   └── helpers.py
│
├── data/
│   └── transactions.csv
│
├── assets/
│   └── style.css
│
├── requirements.txt
└── README.md
Installation and Setup
Step 1: Clone the Repository
git clone https://github.com/your-username/Smart-Expense-Tracker.git
How to Use
1. Open the application dashboard.
2. Navigate to the Add Transaction section.
3. Select Income or Expense.
4. Enter the date, category, amount, and description.
5. Submit the transaction.
6. View the updated financial summary on the dashboard.
7. Use Transaction History to search and review records.
8. Explore Analytics to understand monthly and category-wise spending patterns.
Data Storage
The application uses a CSV file (data/transactions.csv) to store transaction records locally. This helps maintain transaction data between application sessions.
Future Enhancements
- User login and authentication.
- Monthly budget planning.
- Budget limit notifications.
- PDF financial report generation.
- Advanced financial insights.
- Cloud-based data storage.
Project Objective
The main objective of this project is to develop a simple and effective personal finance management system that helps users maintain income and expense records, monitor their financial position, and understand their spending habits through data analytics.
Author
K. Mohammed Wayiz
CSE – Data Analytics
License
This project is developed for academic and educational purposes.
