
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [

   path('', views.login_user, name='login_user'),

   path('login_user/', views.login_user, name='login_user'),
   path('register_user/', views.register_user, name='register_user'),
   path('logout_user/', views.logout_user, name='logout_user'),


   path('home/', views.home, name='home'),

   path('note/delete/<int:note_pk>', views.delete_note, name='delete_note'),
   path('note/add/', views.add_note, name='add_note'),
   path('note/edit/<int:note_pk>', views.edit_note, name='edit_note')





]
