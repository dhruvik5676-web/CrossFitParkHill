# \# CrossFit Park Hill – Gym Membership and Class Management System

# 

# A web-based gym management application developed using Python, Django, Django REST Framework, HTML, CSS, JavaScript, Bootstrap, and SQLite.

# 

# \## Project Overview

# 

# CrossFit Park Hill is designed to simplify gym operations by providing separate facilities for members, trainers, and administrators.

# 

# Members can register, log in, explore gym classes, manage memberships, reserve classes, and view attendance records. Administrators can manage gym operations through the Django administration panel and a custom admin dashboard.

# 

# \## Technologies Used

# 

# \- \*\*Backend:\*\* Python, Django

# \- \*\*API:\*\* Django REST Framework

# \- \*\*Frontend:\*\* HTML5, CSS3, JavaScript, Bootstrap 5

# \- \*\*Database:\*\* SQLite

# \- \*\*Version Control:\*\* Git and GitHub

# 

# \## Main Features

# 

# \### Member Management

# \- Member registration and login

# \- Member dashboard

# \- Member profile management

# \- Independent member and admin authentication

# 

# \### Membership Management

# \- Membership plan management

# \- Basic, Standard, and Premium plans

# \- Membership subscription

# \- Membership status tracking

# 

# \### Trainer Management

# \- Trainer profiles

# \- Trainer specialization

# \- Experience and contact information

# \- Trainer management through Django Admin

# 

# \### Gym Class Management

# \- Explore available gym classes

# \- Trainer assignment

# \- Beginner, Intermediate, and Advanced levels

# \- Class capacity management

# \- Weekly recurring class generation

# 

# \### Reservation Management

# \- Members can request class reservations

# \- Administrators can manage reservation requests

# \- Booking approval and cancellation

# \- Reservation history

# 

# \### Attendance Management

# \- Member attendance records

# \- Check-in and check-out information

# \- Attendance status tracking

# 

# \### Admin Dashboard

# \- Total member statistics

# \- Membership statistics

# \- Class management

# \- Reservation management

# \- Attendance overview

# \- Dashboard charts

# 

# \### REST API

# \- Membership plans API

# \- My memberships API

# \- Trainers API

# \- Gym classes API

# \- My reservations API

# \- My attendance API

# 

# \## Project Structure

# 

# ```text

# CrossFitParkHill/

# │

# ├── accounts/

# ├── attendance/

# ├── config/

# ├── core/

# ├── gym\_admin/

# ├── gym\_classes/

# ├── members/

# ├── memberships/

# ├── reservations/

# ├── trainers/

# ├── static/

# ├── templates/

# ├── manage.py

# ├── requirements.txt

# ├── .gitignore

# └── README.md

# ```

# 

# \## Installation and Setup

# 

# \### 1. Clone the repository

# 

# ```bash

# git clone https://github.com/dhruvik5676-web/CrossFitParkHill.git

# cd CrossFitParkHill

# ```

# 

# \### 2. Create a virtual environment

# 

# ```bash

# python -m venv venv

# ```

# 

# \### 3. Activate the virtual environment

# 

# Windows PowerShell:

# 

# ```powershell

# .\\venv\\Scripts\\Activate.ps1

# ```

# 

# \### 4. Install dependencies

# 

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### 5. Configure environment variables

# 

# Create a `.env` file in the project root:

# 

# ```env

# DJANGO\_SECRET\_KEY=your-generated-secret-key

# ```

# 

# Do not upload the `.env` file to GitHub.

# 

# \### 6. Apply database migrations

# 

# ```bash

# python manage.py migrate

# ```

# 

# \### 7. Create an administrator account

# 

# ```bash

# python manage.py createsuperuser

# ```

# 

# \### 8. Run the development server

# 

# ```bash

# python manage.py runserver

# ```

# 

# Open the application:

# 

# ```text

# http://127.0.0.1:8000/

# ```

# 

# Django Admin:

# 

# ```text

# http://127.0.0.1:8000/admin/

# ```

# 

# \## Running Tests

# 

# Run the Django test suite:

# 

# ```bash

# python manage.py test

# ```

# 

# \## GitHub Repository

# 

# https://github.com/dhruvik5676-web/CrossFitParkHill

# 

# \## Future Improvements

# 

# \- Online payment integration

# \- Email notifications

# \- Advanced reporting

# \- Cloud database integration

# \- Production deployment

# 

# \## Author

# 

# Developed as a Gym Membership and Class Management System project using Django and Python.

# 

# \---

# 

# \*\*CrossFit Park Hill – Build Your Strength, Transform Your Life.\*\*

