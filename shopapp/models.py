from django.db import models
from django.urls import reverse


# 1. Kategoriya modeli - mahsulotlarni guruhlash uchun (masalan: Elektronika, Kiyimlar)
class Category(models.Model):
    name = models.CharField(max_length=200)  # Kategoriya nomi
    # slug - bu URL'da chiroyli ko'rinish uchun (masalan: /category/smart-telefonlar/)
    # unique=True - bir xil slug bo'lishi mumkin emas
    slug = models.SlugField(max_length=200, unique=True)

    class Meta:
        ordering = ['name']  # Bazadan ma'lumot kelganda nomi bo'yicha alifbo tartibida keladi
        indexes = [
            models.Index(fields=['name']),  # Nomi bo'yicha qidiruvni tezlashtirish uchun indeks
        ]
        verbose_name = 'category'  # Admin panelda bittalik nomi
        verbose_name_plural = 'categories'  # Admin panelda ko'plik nomi (Django odatda 's' qo'shadi, bu yerda o'zimiz to'g'irladik)

    def get_absolute_url(self):
        # 'reverse' funksiyasi URL nomini (name) oladi va unga mos keladigan haqiqiy manzilni qaytaradi.
        # Masalan: 'shopapp:product_list_by_category' nomli URLga self.slug (masalan: 'smartfonlar')ni qo'shadi.
        # Natija: /shopapp/smartfonlar/
        return reverse('shopapp:product_list_by_category', args=[self.slug])

    def __str__(self):
        return self.name  # Obyekt chaqirilganda uning nomi ko'rinadi


# 2. Mahsulot modeli
class Product(models.Model):
    # ForeignKey - Mahsulotni kategoriyaga bog'laydi (Bir kategoriyada ko'p mahsulot)
    # related_name='products' - kategoriya orqali unga tegishli mahsulotlarni topish uchun (masalan: cat.products.all())
    # on_delete=models.CASCADE - Kategoriya o'chirilsa, unga tegishli mahsulotlar ham o'chib ketadi
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)

    name = models.CharField(max_length=200)  # Mahsulot nomi
    slug = models.SlugField(max_length=200)  # Mahsulot URL manzili uchun

    # upload_to - Rasmlarni yuklash manzili. %Y/%m/%d - yil/oy/kun papkalariga ajratadi
    # blank=True - Rasm yuklash majburiy emas
    image = models.ImageField(upload_to='products/%Y/%m/%d', blank=True)

    description = models.TextField(blank=True)  # Mahsulot haqida batafsil ma'lumot

    # DecimalField - Pullar bilan ishlashda eng xavfsiz tur (aniqlik yo'qolmaydi)
    # max_digits=10 - Jami raqamlar soni, decimal_places=2 - verguldan keyin 2 ta raqam
    price = models.DecimalField(max_digits=10, decimal_places=2)

    available = models.BooleanField(default=True)  # Mahsulot sotuvda bormi yoki yo'q

    created = models.DateTimeField(auto_now_add=True)  # Yaratilgan vaqtni avtomatik saqlaydi
    update = models.DateTimeField(auto_now=True)  # Har safar tahrirlanganda vaqt yangilanadi

    class Meta:
        ordering = ['name']  # Nomi bo'yicha saralash
        indexes = [
            models.Index(fields=['id', 'slug']),  # ID va Slug bo'yicha qidiruvni tezlashtiradi
            models.Index(fields=['name']),  # Nomi bo'yicha qidiruv indeksi
            models.Index(fields=['-created']),  # Yangi qo'shilgan mahsulotlarni tezroq topish uchun (teskari tartib)
        ]

    def get_absolute_url(self):
        # Bu yerda mahsulotning ID va Slug ma'lumotlarini URLga joylashtiradi.
        # Masalan: ID=5 va Slug='iphone-15' bo'lsa.
        # Natija: /shopapp/5/iphone-15/
        return reverse('shopapp:product_detail', args=[self.id, self.slug])

    def __str__(self):
        return self.name



