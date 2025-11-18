from django.urls import path
from .views import pessoa_list

urlpatterns = [
    path('pessoas/', pessoa_list, name='pessoa-list'),
]
