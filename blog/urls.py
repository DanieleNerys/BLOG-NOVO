from django.urls import path

from . import views


urlpatterns = [

    path('', views.home, name='home'),
    path('contacts/', views.contacts, name='contacts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('login/', views.login_view, name='login'),    # Login do usuário

]
