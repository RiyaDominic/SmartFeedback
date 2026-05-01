from django.test import TestCase
from django.contrib.auth import get_user_model
from textblob import TextBlob
from rest_framework.test import APIClient
from feedback.models import Feedback

User = get_user_model()

class SentimentAnalysisTest(TestCase):
    def test_sentiment_positive_1(self):
        feedback = Feedback.objects.create(message="This is amazing")
        self.assertEqual(feedback.sentiment, 'Positive')

    def test_sentiment_positive_2(self):
        feedback = Feedback.objects.create(message="I love this product")
        self.assertEqual(feedback.sentiment, 'Positive')

    def test_sentiment_negative_1(self):
        feedback = Feedback.objects.create(message="Very bad experience")
        self.assertEqual(feedback.sentiment, 'Negative')

    def test_sentiment_negative_2(self):
        feedback = Feedback.objects.create(message="Not good at all")
        self.assertEqual(feedback.sentiment, 'Negative')

    def test_sentiment_neutral(self):
        feedback = Feedback.objects.create(message="This is average")
        self.assertEqual(feedback.sentiment, 'Neutral')

class FeedbackAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='test@test.com', email='test@test.com', password='password123', role='user')
        self.admin = User.objects.create_user(username='admin@test.com', email='admin@test.com', password='password123', role='admin')

    def test_guest_can_submit_feedback(self):
        response = self.client.post('/api/feedback/', {'message': 'Guest testing...'})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Feedback.objects.count(), 1)
        self.assertIsNone(Feedback.objects.first().user)

    def test_user_can_submit_feedback(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/feedback/', {'message': 'Logged user testing...'})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Feedback.objects.count(), 1)
        self.assertEqual(Feedback.objects.first().user, self.user)

    def test_admin_can_view_all_feedback(self):
        Feedback.objects.create(message='test 1')
        Feedback.objects.create(message='test 2')
        self.client.force_authenticate(user=self.admin)
        response = self.client.get('/api/feedback/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)

    def test_user_cannot_view_all_feedback(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/feedback/')
        self.assertEqual(response.status_code, 403)
