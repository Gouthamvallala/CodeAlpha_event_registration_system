# 🎟️ CodeAlpha – Event Registration System

A robust and scalable **Event Registration System** built using **Django** and **Django REST Framework (DRF)** as part of my CodeAlpha Backend Development Internship.

This backend application allows users to browse upcoming events, view details, register for events, manage their registrations, and empowers event organizers with admin control. All functionalities are exposed via clean and secure RESTful APIs.

---

## 🚀 Features

- 📋 **Event Listing**: View all upcoming events with key details  
- 🔍 **Event Details**: Get full information about a specific event  
- 📝 **User Registration**: Submit registrations for events via API  
- 🔄 **Manage Registrations**: Users can view and cancel their registrations  
- 🧑‍💼 **Admin/Organizer Panel**: Built-in Django admin for event and registration management (optional extension)  
- 🛡️ **Backend API-Driven**: Designed with REST API endpoints using DRF  

---

## 🏗️ Tech Stack

- **Backend Framework:** Django (Python)  
- **API Layer:** Django REST Framework  
- **Database:** SQLite (default, can use PostgreSQL)  
- **Authentication:** Django’s built-in auth system  
- **Tools:** Postman / cURL for API testing  

---

## ⚙️ Installation & Setup

1. **Clone this repository**
   ```bash
   git clone https://github.com/Gouthamvallala/CodeAlpha_event_registration_system.git
   cd CodeAlpha_event_registration_system
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # Linux/macOS
   venv\Scripts\activate       # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework tzdata
   ```

4. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (for admin panel)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the API and Admin**
   - API: `http://127.0.0.1:8000/api/events/`
   - Admin: `http://127.0.0.1:8000/admin/`

---

## 🧠 API Usage

### View all events
`GET /api/events/`

### View event details
`GET /api/events/<event_id>/`

### Register for an event
`POST /api/events/<event_id>/register/`  
Request Body (JSON):
```json
{ "user_id": 1 }
```

### View user registrations
`GET /api/registrations/<user_id>/`

### Cancel registration
`DELETE /api/registrations/cancel/<registration_id>/`

---

## 📁 Project Structure

```
event_system/
│
├── event_system/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── events/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── db.sqlite3
└── manage.py
```

---

## 🎯 Learning Outcomes

- Implemented RESTful APIs with Django REST Framework  
- Designed models with one-to-many relationships (User ↔ Event ↔ Registration)  
- Managed business logic for seat availability and registration cancellation  
- Integrated Django admin for backend management  
- Deployed project-ready structure for API-based systems  

---

## 🧑‍💻 Author

**Vallala Goutham**  
🎓 CodeAlpha Backend Development Intern  
📅 Internship Project: November 2025  
🌐 [GitHub Profile](https://github.com/Gouthamvallala)

---

