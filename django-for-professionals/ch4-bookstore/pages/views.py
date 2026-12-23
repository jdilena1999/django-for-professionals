from django.shortcuts import render

# Create your views here.
from django.views.generic import TemplateView
from .forms import ContactForm
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import FormView

class HomePageView(TemplateView):
    template_name="home.html"

class DataCleaningView(TemplateView):
    template_name="data_cleaning.html"

class DataVisualizationView(TemplateView):
    template_name="data_visualization.html"

class DataForecastingView(TemplateView):
    template_name="data_forecasting.html"

class MeetTheTeamView(TemplateView):
    template_name="meet_the_team.html"

class ContactView(FormView):
    template_name = "contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("home")