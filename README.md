# Smart Feedback Collection and Analysis System

A full-stack Django web application designed to collect, process, and perform real-time sentiment analysis on incoming feedback using `TextBlob`. Featuring custom role-based access control, responsive Bootstrap UI, and interactive Chart.js visualizations.

## 🌟 Features Area

1. **Role-Based Access**
   - **Guests**: Can submit feedback anonymously.
   - **Users**: Register, sign in, manage account, view their own personal feedback history table.
   - **Admin**: Has an exclusive Dashboard containing overview charts and the capability to moderate (delete) any feedback.

2. **Automated Sentiment Analysis**
   - Integrates `TextBlob`. Each feedback submission is automatically evaluated under-the-hood determining its polarity (Positive, Negative, or Neutral) and saved instantly.

3. **Dynamic Visual Analytics**
   - Implements `Chart.js` rendering real-time metrics fetched via Fetch APIs.
   - **Pie Chart**: Visualizing the ratio between Pos, Neg, and Neu sentiment.
   - **Bar Chart**: Visualizing monthly submission trajectories for insights over time.

---

## 🛠️ Tech Stack Requirement Check

- **Backend**: Python 3.10+, Django 4+, Django Rest Framework (DRF)
- **Database**: MySQL Server 8+
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API), Bootstrap 5 CDN, Chart.js CDN
- **Sentiment Core**: TextBlob library

---

## 💾 Database Configuration (MySQL)

**Important**: Ensure you have MySQL Server installed and running locally, typically managed through **MySQL Workbench**.

### 1. Database Creation Steps
Open MySQL Workbench, connect to your root localized instance, open a Query Tab, and execute:
```sql
CREATE DATABASE feedback_system;
-- Default configured user is root with password 'password', update settings.py if yours is different.
```

### 2. Django Database Connection Setting Check
If your credentials differ from the standard configuration in this codebase, open `feedback_system/settings.py` and modify the `DATABASES` dictionary. Example:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'feedback_system',
        'USER': 'root',
        'PASSWORD': 'YOUR_PASSWORD_HERE',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

---

## 🚀 Deployment Guide

### Step 1: Install Python Dependencies
Open PowerShell or Command Prompt at `d:\tcs\feedback_system\` and run:
```bash
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
python -m textblob.download_corpora
```

### Step 2: Database Migrations
Run these commands to apply the models to your MySQL Database:
```bash
python manage.py makemigrations users feedback
python manage.py migrate
```

### Step 3: Populate Mock Data (Optional, Recommended)
We provided a script to clear DB and instantly generate an organic, randomized assortment of users and feedbacks spread across several past months for testing out charts right out of the gate!
```bash
python setup_dummy_data.py
```
*(This logs: `admin@test.com` (pw: admin), and `john@test.com` (pw: password))*

### Step 4: Run the Application Server
```bash
python manage.py runserver
```
Visit http://127.0.0.1:8000/ to utilize your platform.

---

## 📸 Example Screenshots Description

1. **Home Submission Screen**: Shows an inviting form with a "Submit & Analyze" CTA. A badge reveals real-time evaluated sentiment after the fetch cycle closes (Green for Positive).
2. **User Dashboard**: Neatly laid out tabular format populated displaying date, content, and the TextBlob classified trait. Built entirely using asynchronous Fetch JS.
3. **Admin Dashboard (Analytics)**: Presents robust visual graphs utilizing the specific endpoints we curated `GET /api/summary`. It displays dynamic data scaling automatically mapping monthly data distributions.

---

### Security Note
- Implements comprehensive CSRF protection headers mapped explicitly to JS payload executions natively mitigating cross site manipulations.
- Secure, encrypted hashed passwords via built in Auth systems.
- Granular Role access control utilizing the @permission_classes and explicitly managed View checks validating Admin permissions.
