# 🛒 E-Commerce API (Django REST Framework)

A full-featured **E-Commerce Backend API** built with **Django REST Framework (DRF)**, featuring user authentication, product management, cart, wishlist, order processing, and Razorpay payment integration.

---

## 🚀 Features

- 🔐 **JWT Authentication** (Login, Register, Token Refresh)
- 🧑‍💻 **User Roles** – Admin, Subadmin, and User access control
- 🗂️ **Category & Product Management** (CRUD)
- 📦 **Product Variants** (e.g., color, size, storage)
- 🛍️ **Cart Management** – Add, Update, Delete items
- 💖 **Wishlist System** – Save favorite products
- 💳 **Orders & Payments** – Razorpay Integration
- 📄 **Invoice-ready endpoints** for real-world payment flows
- ⚙️ **Role-based permissions** using DRF mixins
- 🧪 **Postman / JWT token-based testing**

---

## 🏗️ Tech Stack

| Component | Technology |
|------------|-------------|
| Backend | Django, Django REST Framework |
| Authentication | JWT (SimpleJWT) |
| Database | SQLite (default) / PostgreSQL (optional) |
| Payments | Razorpay |
| Environment | Python 3.12+ |
| Dev Tools | Postman / VSCode |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/adxsh007/E-Commerce.git
cd E-Commerce
```

### 2️⃣ Create Virtual Environment
```bash
python -m venv env
env\Scripts\activate      # On Windows
# OR
source env/bin/activate   # On Mac/Linux
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser
```bash
python manage.py createsuperuser
```

### 6️⃣ Run Server
```bash
python manage.py runserver
```

---

## 🔑 JWT Authentication

- Register new user  
- Login to receive access and refresh tokens  
- Use `Bearer <token>` for authorization headers in requests  

---

## 💳 Razorpay Integration

Set your Razorpay keys in `settings.py`:
```python
RAZORPAY_KEY_ID = "your_key_id"
RAZORPAY_KEY_SECRET = "your_key_secret"
```

Orders automatically generate a **Razorpay Order ID** during checkout, which can be updated once the payment is successful.

---

## 🧪 Running Tests

```bash
python manage.py test
```

---

## 🔒 Admin Access

Visit:
```
http://127.0.0.1:8000/admin/
```
Login using the superuser credentials created earlier.

---

## 📜 License

This project is licensed under the **MIT License** – free to use, modify, and distribute.

---

## 👨‍💻 Author

**Adarsh G**  
💡 GitHub: [Adxsh007](https://github.com/Adxsh007)
