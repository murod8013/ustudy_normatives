from django.conf import settings
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.shortcuts import render


from .models import Article


from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Article

def home(request):
    query = request.GET.get('q', '')

    articles = Article.objects.all().order_by('-created_at')

    if query:
        articles = articles.filter(title__icontains=query)

    paginator = Paginator(articles, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'articles': page_obj,  # ← bu yerda 'articles' deb nomlash muhim
        'page_obj': page_obj,
        'query': query
    }

    return render(request, 'home.html', context)





