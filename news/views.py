from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Article


class ArticleListView(ListView):
    model = Article
    template_name = "news/article_list.html"
    context_object_name = "articles"
    paginate_by = 10

    def get_queryset(self):
        queryset = Article.objects.filter(is_published=True)
        title_query = self.request.GET.get("title")
        if title_query:
            queryset = queryset.filter(Q(title__icontains=title_query))
        return queryset


class ArticleDetailView(DetailView):
    model = Article
    template_name = "news/article_detail.html"
    context_object_name = "article"
