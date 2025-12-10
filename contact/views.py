from django.shortcuts import render, redirect
from django.views.generic import FormView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import ContactForm

class ContactView(FormView):
    template_name = 'contact/index.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact:success')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Contactez-nous'
        return context
        
    def form_valid(self, form):
        # Ici, vous pourriez ajouter la logique pour envoyer un email
        messages.success(self.request, 'Votre message a été envoyé avec succès !')
        return super().form_valid(form)

class ContactSuccessView(TemplateView):
    template_name = 'contact/success.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Message envoyé avec succès'
        return context
