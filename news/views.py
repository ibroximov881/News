from django.shortcuts import render, get_object_or_404 # pyright: ignore[reportMissingModuleSource]
from django.utils import timezone # pyright: ignore[reportMissingModuleSource]
from datetime import timedelta
from .models import News, Category

# Asosiy sahifa
def home(request):
    # Barcha yangiliklar
    news_list = News.objects.order_by('-created_at')
    
    # Barcha kategoriyalar
    categories = Category.objects.all()

    # Trenddagi yangiliklar (ko‘rilishlar bo‘yicha)
    trending_news = News.objects.filter(is_trending=True).order_by('-views')[:5]

    # Oxirgi 24 soat ichidagi yangiliklar
    last_24_hours = News.objects.filter(
        created_at__gte=timezone.now() - timedelta(hours=24)
    ).order_by('-created_at')

    return render(request, 'home.html', {
        'news_list': news_list,
        'categories': categories,
        'trending_news': trending_news,
        'last_24_hours': last_24_hours
    })

# Yangilik tafsiloti sahifasi
def detail(request, slug):
    article = get_object_or_404(News, slug=slug)
    
    # Ko‘rilishlar sonini oshirish
    article.views += 1
    article.save(update_fields=['views'])

    return render(request, 'detail.html', {'article': article})

# Kategoriya bo‘yicha filtrlangan yangiliklar
def category_view(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    news_list = News.objects.filter(category=category).order_by('-created_at')
    categories = Category.objects.all()

    return render(request, 'category.html', {
        'news_list': news_list,
        'categories': categories,
        'selected_category': category
    })

# Qidiruv funksiyasi
def search(request):
    query = request.GET.get('q', '')
    news_list = News.objects.filter(title__icontains=query).order_by('-created_at')
    categories = Category.objects.all()

    return render(request, 'search_results.html', {
        'news_list': news_list,
        'categories': categories,
        'query': query
    })
