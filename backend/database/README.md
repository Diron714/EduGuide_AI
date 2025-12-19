# Database Setup Guide

This directory contains the MySQL database schema and seed data for the EduGuide AI Agent.

## Files

- `schema.sql` - Complete database schema with all 8 tables
- `seed_data.sql` - Sample Sri Lankan university data
- `mysql.py` - Python database connection and query functions

## Setup Instructions

### 1. Install MySQL

Make sure MySQL Server is installed and running on your system.

### 2. Create Database

```sql
CREATE DATABASE eduguide_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. Run Schema

```bash
mysql -u root -p eduguide_db < schema.sql
```

### 4. Load Seed Data

```bash
mysql -u root -p eduguide_db < seed_data.sql
```

### 5. Configure Environment Variables

Create a `.env` file in the `backend/` directory:

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=eduguide_db
```

### 6. Install Python Dependencies

```bash
pip install mysql-connector-python
```

## Database Structure

The database contains 8 main tables:

1. **universities** - All Sri Lankan universities
2. **courses** - Academic programs
3. **streams** - A/L subject streams
4. **eligibility_rules** - Z-score cutoffs and requirements
5. **scholarships** - Scholarship information
6. **hostels** - Hostel/accommodation details
7. **admission_procedures** - UGC admission steps
8. **faqs** - Frequently asked questions

## Important Notes

⚠️ **The Z-scores in `seed_data.sql` are EXAMPLE values only.**

Before using in production, replace them with actual data from:
- UGC Handbooks
- Official university websites
- Department of Examinations

## Testing Connection

You can test the database connection using Python:

```python
from database.mysql import db

if db.test_connection():
    print("✅ Database connected successfully!")
else:
    print("❌ Database connection failed")
```

