from django.shortcuts import render, get_object_or_404
from .models import Category, Product


# 1. Mahsulotlar ro'yxatini ko'rsatuvchi funksiya
def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()  # Barcha kategoriyalarni bazadan olish
    products = Product.objects.filter(available=True)  # Faqat sotuvda bor (available=True) mahsulotlarni olish

    # Agar URL orqali kategoriya slug'i (masalan, /smartfonlar/) kelsa:
    if category_slug:
        # Shu slugga ega kategoriyani topish, topilmasa 404 xatosi berish
        category = get_object_or_404(Category, slug=category_slug)
        # Mahsulotlarni faqat tanlangan kategoriya bo'yicha saralash
        products = products.filter(category=category)

    # Ma'lumotlarni HTML shablonga yuborish
    return render(request,
                  'shopapp/product/list.html',
                  {'category': category,
                   'categories': categories,
                   'products': products})


# 2. Bitta mahsulot haqida batafsil ma'lumot ko'rsatuvchi funksiya
def product_detail(request, id, slug):
    # Mahsulotni ID, SLUG va mavjudligiga qarab qidirish
    # Bu usul xavfsizlik va SEO uchun yaxshi (ID va Slug bir-biriga mos kelishi shart)
    product = get_object_or_404(Product, id=id, slug=slug, available=True)

    # Topilgan mahsulotni detail.html sahifasiga yuborish
    return render(request, 'shopapp/product/detail.html', {'product': product})
