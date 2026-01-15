from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    # Landing page
    path('', views.index, name='index'),

    # Variant 1: Traditional Django Forms + Vue UI Enhancement
    path('variant1/', views.variant1_list, name='v1_list'),
    path('variant1/create/', views.variant1_create, name='v1_create'),
    path('variant1/update/<int:task_id>/', views.variant1_update, name='v1_update'),
    path('variant1/delete/<int:task_id>/', views.variant1_delete, name='v1_delete'),

    # Variant 2: Server-Rendered + Vue Client-Side Reactivity
    path('variant2/', views.variant2_list, name='v2_list'),
    path('variant2/create/', views.variant2_create, name='v2_create'),
    path('variant2/update/<int:task_id>/', views.variant2_update, name='v2_update'),
    path('variant2/delete/<int:task_id>/', views.variant2_delete, name='v2_delete'),
]
