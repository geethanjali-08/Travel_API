from django.urls import path
from . import views

urlpatterns = [
   path("travel/add/",views.AddTravelView.as_view(),name="Addtravel"),
   path("travel/list/",views.TravellistView.as_view(),name="TravelList")
]
