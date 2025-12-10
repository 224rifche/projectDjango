from django.shortcuts import render
from django.views.generic import ListView

class BlogView(ListView):
    template_name = 'blog/index.html'
    context_object_name = 'articles'
    
    def get_queryset(self):
        # Données factices pour les articles
        return [
            {'titre': 'Premier article', 'contenu': 'Contenu du premier article...'},
            {'titre': 'Deuxième article', 'contenu': 'Contenu du deuxième article...'},
            {'titre': 'Troisième article', 'contenu': 'Contenu du troisième article...'},
        ]
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Blog'
        return context
