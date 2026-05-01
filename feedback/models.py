from django.db import models
from django.conf import settings
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Initialize analyzer globally to avoid reloading lexicons repeatedly
try:
    analyzer = SentimentIntensityAnalyzer()
except LookupError:
    nltk.download('vader_lexicon')
    analyzer = SentimentIntensityAnalyzer()

class Feedback(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    message = models.TextField()
    sentiment = models.CharField(max_length=20, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.sentiment:
            score = analyzer.polarity_scores(self.message)
            compound = score['compound']
            
            if compound >= 0.05:
                self.sentiment = "Positive"
            elif compound <= -0.05:
                self.sentiment = "Negative"
            else:
                self.sentiment = "Neutral"
            
            print(f"[VADER] message={self.message!r} scores={score} result={self.sentiment}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.id} - {self.sentiment}"
