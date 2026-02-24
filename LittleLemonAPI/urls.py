from django.urls import path
from . import views

urlpatterns = [
    path('menu-items/', views.menu_items, name='menu-items'),
    #path('menu-items/', views.MenuItemsList.as_view(), name='menu-items'),
    path('menu-items/<int:pk>/', views.single_menu_item, name='menu-items-detail'),
    #path('menu-items',views.MenuItemsView.as_view()),
    #path('menu-items/<int:pk>',views.SingleMenuItemView.as_view()),
    path('categories/<int:pk>',views.categories_detail, name='category-detail')
]