from django.urls import path
from . import views 

urlpatterns = [
    path('blog/', views.som, name='sum')
]