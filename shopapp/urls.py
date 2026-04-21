from django.urls import path
from . import views  # Shu papkadagi views.py faylini chaqirib olamiz

# 1. Ilova nomi (App Namespace)
# Bu boshqa ilovalardagi (masalan, 'cart', 'orders') bir xil nomli
# URLlar bilan adashib ketmaslik uchun kerak.
# HTMLda {% url 'shopapp:product_list' %} deb chaqirishga imkon beradi.
app_name = 'shopapp'

urlpatterns = [
    # 2. Asosiy sahifa (Barcha mahsulotlar ro'yxati)
    # Manzil: http://127.0.0.1:8000/
    path('', views.product_list, name='product_list'),

    # 3. Kategoriya bo'yicha saralangan ro'yxat
    # Manzil: http://127.0.0.1:8000/smartfonlar/
    # <slug:category_slug> - bu URLning o'zgaruvchan qismi.
    # U view funksiyasiga 'category_slug' argumenti sifatida uzatiladi.
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),

    # 4. Mahsulotning batafsil sahifasi
    # Manzil: http://127.0.0.1:8000/25/iphone-15-pro/
    # <int:id> - mahsulotning bazadagi tartib raqami (butun son)
    # <slug:slug> - mahsulotning URL uchun mo'ljallangan nomi (matn)
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),
]