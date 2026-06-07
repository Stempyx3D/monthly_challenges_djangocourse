from . import views
from django.urls import path

urlpatterns = [
    path("", views.htmlindex, name="index"),
    path("<int:month>", views.index_by_number, name="month-by-number"),
    path("<str:month>", views.index, name="month-by-name"),
]