from django.urls import path

from Branapp import views

urlpatterns = [

path('',views.home,name='my_home'),

path('aboutus/',views.about,name='my_about'),

path('ourservices/',views.home,name='my_services'),

path('contacts/',views.ourservices,name='my_contacts'),

path('gallery/',views.ourservices,name='my_gallery'),

path('products/',views.ourservices,name='my_products'),


]