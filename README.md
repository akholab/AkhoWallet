# AkhoWallet

A comprehensive personal finance management application built with Django and Vue.js.

## 🚀 Features

- **User Authentication**: Secure login and registration system
- **Budget Management**: Hierarchical budget planning with parent-child relationships
- **Budget Tracking**: Historical budget records with interactive visualizations
- **Portfolio Management**: Investment portfolio tracking (in development)
- **Account Management**: Credit cards and bank accounts tracking (planned)
- **Transaction Management**: Expense and income tracking (planned)

## 🛠️ Tech Stack

### Backend
- **Django 5.2.2**: Web framework
- **Django REST Framework**: API development
- **SQLite**: Database (development)
- **JWT Authentication**: Secure token-based authentication
- **CORS Headers**: Cross-origin request handling

### Frontend
- **Vue.js 3**: Progressive JavaScript framework
- **Vue Router**: Client-side routing
- **Vuex**: State management
- **Chart.js**: Data visualization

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
   cd akho-wallet-frontend/akho-wallet-frontend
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
│   └── akho-wallet-frontend/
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
cd akho-wallet-frontend/akho-wallet-frontend
npm run test:unit
```

## 📊 API Documentation

### Authentication Endpoints
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout

### Budget Endpoints
- `GET /api/budgets/` - List budgets
- `POST /api/budgets/` - Create budget
- `GET /api/budgets/{id}/` - Get budget details
- `PUT /api/budgets/{id}/` - Update budget
- `DELETE /api/budgets/{id}/` - Delete budget

### Budget Plan Endpoints
- `GET /api/budget-plans/` - List budget plans
- `POST /api/budget-plans/` - Create budget plan
- `GET /api/budget-plans/{id}/` - Get budget plan details

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support, email support@akholab.com or create an issue in the GitHub repository.

## 🗺️ Roadmap

- [ ] Portfolio tracking implementation
- [ ] Account and card management
- [ ] Transaction tracking
- [ ] Mobile app development
- [ ] Advanced analytics and reporting
- [ ] Multi-currency support
- [ ] Investment recommendations
- [ ] Budget automation features

---

**Developed by [AkhoLab](https://github.com/akholab)**
