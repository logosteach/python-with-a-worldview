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
    # Create a new prayer topic
    path('new_topic/', views.new_topic, name='new_topic'),
    # Page for adding a new entry
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    # Page for editing an entry
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),
    # Delete an entry
    path('delete_entry/<int:entry_id>/', views.delete_entry, name='delete_entry'),
    # Delete a topic
    path('delete_topic/<int:topic_id>/', views.delete_topic, name='delete_topic'),
]
