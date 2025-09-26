from django.urls import path
from .views import (
    shahar, viloyat, mamlakat, shahar_viloyat, shahar_viloyat_mamlakat,
    all_news, detail, YangiliklarList, KitobList, Sevimli_filmlarList
)

urlpatterns = [
    
    path('yangiliklar_list/', YangiliklarList.as_view(), name='yangiliklar_list'),
    path('shahar/', shahar, name='shahar'),
    path('viloyat/', viloyat, name='viloyat'),
    path('mamlakat/', mamlakat, name='mamlakat'),
    path('shahar-viloyat/', shahar_viloyat, name='shahar_viloyat'),
    path('shahar-viloyat-mamlakat/', shahar_viloyat_mamlakat, name='shahar_viloyat_mamlakat'),
    path('all_news/', all_news, name='all_news'),
    path('detail/<int:id>/', detail, name='detail'),
    path('kitob_list/', KitobList.as_view(), name='kitob_list'),
    path('sevimli_filmlar/', Sevimli_filmlarList.as_view(), name='sevimli_filmlar/')
]
