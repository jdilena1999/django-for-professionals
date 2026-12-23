from django.urls import path

from .views import HomePageView,DataCleaningView,DataVisualizationView,DataForecastingView,MeetTheTeamView,ContactView

urlpatterns = [
    path("",HomePageView.as_view(),name="home"),
    path("data-cleaning/",DataCleaningView.as_view(),name='data_cleaning'),
    path("data-visualization/",DataVisualizationView.as_view(),name='data_visualization'),
    path("data-forecasting/",DataForecastingView.as_view(),name='data_forecasting'),
    path("meet-the-team/",MeetTheTeamView.as_view(),name="meet_the_team"),
    path("contact/",ContactView.as_view(),name="contact")
]