# project_2/journal/models.py
from django.db import models
from django.contrib.auth.models import User


class Topic(models.Model):
    """A topic the user wants to pray about."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """Return a string representation of the model."""
        return self.text


class Entry(models.Model):
    """A specific entry to pray about."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return a string representation of the model."""
        if len(self.text) > 50:
            # If the entry is long, we only need to see the first
            # 50 characters of it.
            return f"{self.text[:50]}..."
        return self.text
