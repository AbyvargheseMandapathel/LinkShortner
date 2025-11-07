# Link Shortener MVP

A production-ready Link Shortener application built with Django (REST API) and Next.js (React frontend) with JWT authentication, user and admin dashboards, ad interstitial page, and analytics.

## Features

- JWT Authentication (signup, login, user info)
- Link shortening with optional custom codes
- Ad interstitial page with 5-second redirect
- Analytics dashboard with click tracking
- User dashboard to manage links
- Admin dashboard with global statistics

## Tech Stack

### Backend
- Django 5
- Django REST Framework
- djangorestframework-simplejwt for JWT auth
- SQLite database (default)

### Frontend
- Next.js 14
- TypeScript
- Tailwind CSS
- Axios for API calls

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Create a superuser (optional):
   ```bash
   python manage.py shell -c "from users.models import User; user = User.objects.create(email='admin@example.com', is_staff=True, is_superuser=True, is_admin=True); user.set_password('admin'); user.save()"
   ```

7. Start the development server:
   ```bash
   python manage.py runserver
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

## Usage

1. Start both the backend and frontend servers
2. Visit `http://localhost:3000` in your browser
3. Sign up for a new account or log in with existing credentials
4. Create short links and view analytics
5. Admin users can access the admin dashboard at `/admin`

## API Endpoints

### Authentication
- `POST /api/auth/signup/` - Create user
- `POST /api/auth/login/` - Login and get JWT tokens
- `GET /api/auth/me/` - Get current user info

### Links
- `POST /api/links/create/` - Create a new short link
- `GET /api/links/my-links/` - Get all links for current user
- `GET /api/links/<short_code>/` - Get link details

### Analytics
- `GET /api/analytics/<short_code>/` - Get analytics for a link

### Admin
- `GET /api/admin/dashboard/` - Get admin dashboard data

## Environment Variables

### Frontend
Create a `.env` file in the frontend directory:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

## Project Structure

```
linkshortner/
├── backend/
│   ├── core/          # Django settings and main config
│   ├── users/         # User management and auth
│   ├── links/         # Link shortening functionality
│   ├── analytics/     # Analytics tracking
│   └── admin_dashboard/ # Admin dashboard
└── frontend/
    ├── app/           # Next.js app router pages
    │   ├── login/
    │   ├── signup/
    │   ├── dashboard/
    │   ├── admin/
    │   └── r/[shortcode]/
    └── components/    # React components
```