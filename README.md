# Rain Prediction Application

A Django application that predicts rain probability using OpenWeatherMap API.

## Features
- User authentication (signup/login)
- Rain prediction by location and date
- Prediction history tracking

## Setup

1. Clone the repository
2. Create and activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Create `.env` file with your secret key
5. Set up PostgreSQL database and update `config.json`
6. Run migrations: `python manage.py migrate`
7. Create superuser: `python manage.py createsuperuser`
8. Run development server: `python manage.py runserver`

## API Endpoints

### Authentication
- POST `/accounts/signup/` - User registration
- POST `/accounts/login/` - User login
- GET `/accounts/logout/` - User logout

### Predictions
- GET `/predictions/` - Prediction form
- POST `/predictions/` - Submit prediction request
- GET `/predictions/result/` - View prediction results

## Example Requests

### User Registration
```bash
curl -X POST http://localhost:8000/accounts/signup/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "testpass123",
    "email": "test@example.com"
  }'