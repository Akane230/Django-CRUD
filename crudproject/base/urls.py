from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.create_record),
    path('list/', views.read_records),
    path('update/<int:record_id>/', views.update_record),
    path('delete/<int:record_id>/', views.delete_record)
]

