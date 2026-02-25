from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Article


class ArticleModelTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(username="ivan", password="testpass123")

    def test_article_str_returns_title(self):
        article = Article.objects.create(
            title="Пример новости",
            content="Текст новости",
            author=self.user,
            is_published=True,
        )
        self.assertEqual(str(article), "Пример новости")

    def test_article_ordering_by_created_at_desc(self):
        first_article = Article.objects.create(
            title="Первая",
            content="Первая",
            author=self.user,
            is_published=True,
        )
        second_article = Article.objects.create(
            title="Вторая",
            content="Вторая",
            author=self.user,
            is_published=True,
        )
        queryset = list(Article.objects.all())
        self.assertEqual(queryset[0], second_article)
        self.assertEqual(queryset[1], first_article)


class ArticleViewsTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(username="petr", password="testpass123")
        self.article_published = Article.objects.create(
            title="Опубликованная новость",
            content="Содержимое опубликованной новости",
            author=self.user,
            is_published=True,
        )
        self.article_hidden = Article.objects.create(
            title="Черновик",
            content="Черновик новости",
            author=self.user,
            is_published=False,
        )

    def test_article_list_shows_only_published(self):
        url = reverse("news:article_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        articles = response.context["articles"]
        self.assertIn(self.article_published, articles)
        self.assertNotIn(self.article_hidden, articles)

    def test_article_list_title_filter(self):
        url = reverse("news:article_list")
        response = self.client.get(url, {"title": "Опубликованная"})
        self.assertContains(response, "Опубликованная новость")
        self.assertNotContains(response, "Черновик")

    def test_article_detail_view(self):
        url = reverse("news:article_detail", args=[self.article_published.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.article_published.title)
        self.assertContains(response, self.article_published.content)
