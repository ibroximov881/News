from django.urls import path # pyright: ignore[reportMissingModuleSource]
from . import views

urlpatterns = [
    # Asosiy sahifa
    path('', views.home, name='home'),

    # Yangilik tafsilotlari sahifasi
    path('news/<slug:slug>/', views.detail, name='detail'),

    # Kategoriya bo‘yicha yangiliklar
    path('category/<int:category_id>/', views.category_view, name='category'),

    # Qidiruv sahifasi
    path('search/', views.search, name='search'),

    
]
