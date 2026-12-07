# project_2/journal/views.py
from django.shortcuts import render, get_object_or_404

from .models import Topic


def index(request):
    """The home page for the journal app."""
    return render(request, 'journal/index.html')


def topics(request):
    """Show all topics."""
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'journal/topics.html', context)


def topic(request, topic_id):
    """Show a single topic and all its entries."""
    topic = get_object_or_404(Topic, id=topic_id)

    # Get the entries associated with this topic, newest first.
    entries = topic.entry_set.order_by('-date_added')

    # Our context ship contains two passengers this time.
    context = {'topic': topic, 'entries': entries}
    return render(request, 'journal/topic.html', context)
