from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('mehandidesigns/', views.mehandidesigns, name='mehandidesigns'),

    path('book/', views.book, name='book'),

    path('login/', views.login_view, name='login'),

    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('beautician/', views.beautician, name='beautician'),
    path('mehandibooking/',views.mehandibooking,name='mehandibooking'),
    path('beauticianbooking/', views.beauticianbooking, name='beauticianbooking'),
    path('beautician-confirmation/<int:booking_id>/',views.beautician_confirmation,name='beautician_confirmation'),
    path('mehandibooking/',views.mehandibooking,name='mehandibooking'),

    path('mehandi-confirmation/<int:order_id>/',views.mehandi_confirmation,name='mehandi_confirmation'),
    path('apply/', views.apply, name='apply'),

    path('my-application/',views.my_application,name='my_application'),

]
