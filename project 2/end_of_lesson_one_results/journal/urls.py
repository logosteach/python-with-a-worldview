# project_2/journal/urls.py
"""Defines URL patterns for the journal app."""
from django.urls import path

from . import views

app_name = 'journal'
urlpatterns = [
    # Home page
    path('', views.index, name='index'),
    # Show a list of topics
    path('topics/', views.topics, name='topics'),
    # A page for a specific topic
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]
