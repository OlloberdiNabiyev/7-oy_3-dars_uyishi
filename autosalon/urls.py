from django.urls import path
from .views import home,car_detail,filter_car,add_brand,add_car,delete_brand,delete_car,update_brand,update_car,add_comment

urlpatterns = [
    path('',home,name='home'),
    path('car/<int:id>/',car_detail,name='detail'),
    path('filter_car/<int:brand_id>/',filter_car,name='filter'),
    path('add/brand/',add_brand,name='add_brand'),
    path('add/car/',add_car,name='add_car'),
    path('delete/brand/<int:id>/',delete_brand,name='delete_brand'),
    path('delete/car/<int:id>/',delete_car,name='delete_car'),
    path('update/brand/<int:id>/',update_brand,name='update_brand'),
    path('update/car/<int:id>',update_car,name='update_car'),
    path('add/coment/',add_comment,name='add_comment')
]