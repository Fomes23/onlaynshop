from django.contrib import admin
from .models import Category, Product


# 1. Kategoriyalarni admin panelda sozlash
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    # Admin ro'yxatida ko'rinadigan ustunlar
    list_display = ['name', 'slug']

    # Kategoriya nomini yozganingizda, slug avtomatik to'ldiriladi
    # Masalan: "Maishiy texnika" -> "maishiy-texnika"
    prepopulated_fields = {'slug': ('name',)}


# 2. Mahsulotlarni admin panelda sozlash
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Ro'yxat sahifasida ko'rinadigan ustunlar
    list_display = ['name', 'slug', 'price', 'available', 'created', 'update']

    # O'ng tomonda turadigan filtrlar paneli (mahsulotlarni saralash uchun)
    list_filter = ['available', 'created', 'update']

    # Ro'yxatning o'zida tahrirlash imkoniyati (mahsulot ichiga kirmasdan turib)
    # Narxni va sotuvda bor/yo'qligini tezda o'zgartirish uchun juda qulay
    list_editable = ['price', 'available']

    # Mahsulot nomidan foydalanib slugni avtomatik yasash
    prepopulated_fields = {'slug': ('name',)}
