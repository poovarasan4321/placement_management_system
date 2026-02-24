from django.contrib import admin
from django.urls import path, include
from placement_app import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Home),
    path('add-student/', views.add_student, name='add_student'),
    path('add-company/', views.add_company, name='add_company'),
    path('final-status/', views.final_status, name='final_status'),
    path('update-student/<int:id>/', views.update_student, name='update_student'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

]

