import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "feedback_system.settings")
django.setup()

from django.contrib.auth import get_user_model
from feedback.models import Feedback
from datetime import timedelta
from django.utils import timezone
import random

User = get_user_model()

def create_sample_data():
    print("Clearing existing data...")
    Feedback.objects.all().delete()
    User.objects.all().delete()

    print("Creating Admin user...")
    admin = User.objects.create_superuser(username='admin@test.com', email='admin@test.com', password='admin', name='Admin One', role='admin')

    print("Creating Regular users...")
    user1 = User.objects.create_user(username='john@test.com', email='john@test.com', password='password', name='John Doe', role='user')
    user2 = User.objects.create_user(username='jane@test.com', email='jane@test.com', password='password', name='Jane Smith', role='user')

    feedbacks = [
        # Positive
        ("The new dashboard interface is incredibly smooth and intuitive to use. Great job!", user1),
        ("I absolutely love the sentiment analysis feature! It is lightning fast.", user2),
        ("Very satisfied with the customer support I received yesterday.", None),
        ("Fantastic update, fixes all the issues I was having before. Highly recommended.", user1),
        
        # Negative
        ("The site takes way too long to load on mobile browsers. Completely useless.", user2),
        ("I am very disappointed with the latest pricing changes.", user1),
        ("Awful experience. The page crashed right after I clicked submit.", None),
        ("Terrible service, no one responded to my ticket for days.", user2),

        # Neutral
        ("I noticed the button color was changed from blue to dark blue.", user1),
        ("Can we have an option to export data as PDF in the future?", None),
        ("The login page is located at the top right now.", user2),
        ("I think the application is working as expected.", user1)
    ]

    print("Generating Feedback entries (with randomized dates)...")
    for msg, user in feedbacks:
        fb = Feedback(message=msg, user=user)
        fb.save() # Saves and auto-analyzes sentiment
        
        # Modify timestamp slightly to simulate past data (for monthly charts)
        fb.timestamp = timezone.now() - timedelta(days=random.randint(1, 90))
        fb.save(update_fields=['timestamp'])

    print("Successfully generated mock data.")
    print("Admin Email: admin@test.com | Password: admin")
    print("User Email: john@test.com | Password: password")

if __name__ == '__main__':
    create_sample_data()
