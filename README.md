# AkhoWallet

A comprehensive personal finance management application built with Django and Vue.js.

## 🚀 Features

### ✅ Implemented
- **User Authentication**: Secure login and registration system with user profiles
- **Budget Management**: Hierarchical budget planning with parent-child relationships
- **Budget Tracking**: Historical budget records with interactive visualizations
- **Budget Planning**: Monthly budget plans with income allocation
- **Dashboard**: Overview of budgets and recent activity
- **Responsive UI**: Modern interface built with SB Admin 2 template

### 🚧 In Development
- **Portfolio Management**: Investment portfolio tracking (models created)
- **Enhanced Budget History**: Improved table design with sorting and filtering
- **Mobile Optimization**: Better mobile view support

### 📋 Planned
- **Account Management**: Credit cards and bank accounts tracking
- **Transaction Management**: Expense and income tracking
- **Advanced Analytics**: Detailed financial reporting and insights

## 🛠️ Tech Stack

### Backend
- **Django 5.2.2**: Web framework
- **Django REST Framework 3.16.0**: API development
- **SQLite**: Database (development)
- **Token Authentication**: Secure token-based authentication
- **CORS Headers**: Cross-origin request handling
- **Pillow 11.3.0**: Image processing for user profiles

### Frontend
- **Vue.js 3.2.13**: Progressive JavaScript framework
- **Vue Router 4.0.3**: Client-side routing
- **Vuex 4.0.0**: State management
- **Element Plus 2.11.1**: UI component library
- **Chart.js 4.4.0**: Data visualization
- **ApexCharts 5.3.4**: Advanced charting library
- **ECharts 6.0.0**: Interactive charts
- **Axios 1.6.0**: HTTP client

## 📋 Prerequisites

- Python 3.8+
- Node.js 14+
- npm or yarn

## 🚀 Installation

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone git@github.com:akholab/AkhoWallet.git
   cd AkhoWallet
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r reqs.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

The Django backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd akho-wallet-frontend/frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Run the development server**
   ```bash
   npm run serve
   ```

The Vue.js frontend will be available at `http://localhost:8080`
## 🎨 Design Template Reference
This project uses the SB Admin 2 Bootstrap template for UI layout and styling:
- https://github.com/startbootstrap/startbootstrap-sb-admin-2

## 📁 Project Structure

```
AkhoWallet/
├── applications/           # Django apps
│   ├── Accounts/          # User authentication
│   ├── Budget/            # Budget management
│   └── Portfolio/         # Portfolio tracking
├── settings/              # Django settings
├── akho-wallet-frontend/  # Vue.js frontend
│   └── frontend/
│       ├── src/
│       │   ├── components/  # Vue components
│       │   ├── views/       # Page views
│       │   ├── services/    # API services
│       │   └── store/       # Vuex store
│       └── public/
├── manage.py
├── reqs.txt
└── README.md
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
```

### Django Settings

The main settings are in `settings/settings.py`. For production, consider:

- Setting `DEBUG=False`
- Using a production database (PostgreSQL recommended)
- Configuring static file serving
- Setting up proper CORS settings

## 🧪 Testing

Run Django tests:
```bash
python manage.py test
```

Run frontend tests:
```bash
cd akho-wallet-frontend/frontend
npm run test:unit
```

## 📊 API Documentation

### Authentication Endpoints
- `POST /api/accounts/register/` - User registration
- `POST /api/accounts/login/` - User login
- `POST /api/accounts/logout/` - User logout
- `GET /api/accounts/current-user/` - Get current user info

### User Profile Endpoints
- `GET /api/accounts/profile/` - Get user profile
- `PUT /api/accounts/profile/` - Update user profile
- `POST /api/accounts/profile/change-password/` - Change password

### Budget Endpoints
- `GET /api/budget/budgets/` - List budgets (hierarchical order)
- `POST /api/budget/budgets/` - Create budget
- `GET /api/budget/budgets/{id}/` - Get budget details
- `PUT /api/budget/budgets/{id}/` - Update budget
- `DELETE /api/budget/budgets/{id}/` - Delete budget
- `GET /api/budget/budgets/with_tags/` - Get budgets with tags
- `GET /api/budget/budgets/search/` - Search budgets

### Tag Endpoints
- `GET /api/budget/tags/` - List tags
- `POST /api/budget/tags/` - Create tag
- `GET /api/budget/tags/{id}/` - Get tag details
- `PUT /api/budget/tags/{id}/` - Update tag
- `DELETE /api/budget/tags/{id}/` - Delete tag

### Budget Plan Endpoints
- `GET /api/budget/budgetplans/` - List budget plans
- `POST /api/budget/budgetplans/` - Create budget plan
- `GET /api/budget/budgetplans/{id}/` - Get budget plan details
- `PUT /api/budget/budgetplans/{id}/` - Update budget plan
- `DELETE /api/budget/budgetplans/{id}/` - Delete budget plan

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📈 Current Development Status

### ✅ Completed Features
- User authentication and profile management
- Hierarchical budget system with parent-child relationships
- Budget planning with monthly income allocation
- RESTful API with comprehensive endpoints
- Modern Vue.js frontend with Element Plus UI
- Responsive dashboard with budget overview

### 🚧 Active Development
- Budget history table improvements
- Interactive chart enhancements
- Mobile view optimization
- Dashboard modularization

### ⚠️ Known Issues
- Portfolio app models are empty (placeholder)
- Some frontend components need mobile optimization
- Budget history table needs better formatting and interactivity

## 🆘 Support

For support, email support@akholab.com or create an issue in the GitHub repository.

## 🗺️ Roadmap

### Short Term (Current Development)
- [ ] **Enhanced Budget History**: Improve table design with sorting, filtering, and better date formatting
- [ ] **Interactive Charts**: Make pie charts interactive and move outside tables
- [ ] **Dashboard Improvements**: Show budget history in dashboard with totals
- [ ] **Mobile Optimization**: Fix mobile views and responsive design
- [ ] **Modular Dashboard**: Refactor HomeView to DashboardView with modular design

### Medium Term
- [ ] **Portfolio Tracking**: Complete investment portfolio management
- [ ] **Account Management**: Credit cards and bank accounts tracking
- [ ] **Transaction Management**: Expense and income tracking system
- [ ] **Budget Plan Management**: Enhanced budget planning with record management
- [ ] **User Interface**: Profile menu improvements and user icon display

### Long Term
- [ ] **Mobile App**: Native mobile application development
- [ ] **Advanced Analytics**: Detailed financial reporting and insights
- [ ] **Multi-currency Support**: International currency handling
- [ ] **Investment Recommendations**: AI-powered investment suggestions
- [ ] **Budget Automation**: Automated budget allocation and tracking
- [ ] **Card/Symbol Integration**: Link budgets to specific cards and investment symbols

---

**Developed by [AkhoLab](https://github.com/akholab)**
