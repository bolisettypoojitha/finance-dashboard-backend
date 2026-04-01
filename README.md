# Finance Data Processing and Access Control Backend

A Flask-based backend for a finance dashboard with Role-Based Access Control (RBAC).

## Features

- **User & Role Management**: Create, update, and manage users with roles (`admin`, `analyst`, `viewer`).
- **Financial Records**: CRUD operations for transactions with filtering (type, category, date).
- **Dashboard Summary**: Aggregated data including total income/expense, net balance, category-wise totals, recent activity, and monthly trends.
- **Access Control**: Role-based restriction on endpoints.
  - `admin`: Full access (Users & Records).
  - `analyst`: View records and dashboard summaries.
  - `viewer`: Only view records.
- **User Status**: Restrict access for inactive users.
- **Pagination**: Support for paginated record listings.
- **Data Persistence**: Uses SQLite for simplicity.

## Setup & Running

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Seed the Database**:
   This will create `finance.db` and populate it with sample data.
   ```bash
   python seed.py
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```
   The server will start at `http://127.0.0.1:5000`.

## API Documentation (Mock Auth)

This backend uses mock authentication via request headers.

- `role`: The user's role (`admin`, `analyst`, `viewer`).
- `email`: (Optional) The user's email to check if the account is active.

### Endpoints

#### Users (Admin only)
- `GET /users`: List all users.
- `POST /users`: Create a new user.
- `GET /users/<id>`: Get user details.
- `PUT /users/<id>`: Update user.
- `DELETE /users/<id>`: Delete user.

#### Records
- `GET /records`: List records (supports `type`, `category`, `date` filters and `page`, `per_page` pagination).
- `POST /records`: Create record (Admin only).
- `GET /records/<id>`: Get record details.
- `PUT /records/<id>`: Update record (Admin only).
- `DELETE /records/<id>`: Delete record (Admin only).

#### Dashboard
- `GET /dashboard/summary`: Get aggregated finance data (Admin & Analyst only).

## Assumptions

- **Authentication**: Mocked using `role` and `email` headers for simplicity, as per assignment flexibility.
- **Date Format**: Assumed `YYYY-MM-DD` for trends and filtering.
- **Roles**: 
  - `admin`: Can manage everything.
  - `analyst`: Can view everything but cannot create/edit.
  - `viewer`: Can only view raw records, no dashboard summaries.
