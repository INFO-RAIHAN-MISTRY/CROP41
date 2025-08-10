from django.contrib import admin
from django.urls import path
from .views import about, contact, home

''' path('url/', view_function, name="urlname") '''

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name="home"),
    path('about/', about, name="about"),
    path('contact/', contact, name="contact")
]
