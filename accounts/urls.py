from django.urls import path
from . import views
urlpatterns = [
    path('',views.home, name='home'),
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/edit/<int:subject_id>/', views.edit_subject, name='edit_subject'),
    path('subjects/delete/<int:subject_id>/', views.delete_subject, name='delete_subject'),
]