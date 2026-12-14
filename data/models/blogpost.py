from ckeditor_uploader.fields import RichTextUploadingField
from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

from common.utils.utils import sanitize_html

from .blogtag import BlogTag


class BlogPost(models.Model):
    title = models.TextField(verbose_name="titre")
    tagline = models.TextField(null=True, blank=True, verbose_name="description courte")
    display_date = models.DateField(default=timezone.now, verbose_name="date affichée")
    body = RichTextUploadingField(null=True, blank=True, verbose_name="contenu")
    published = models.BooleanField(default=False, verbose_name="publié")
    author = models.ForeignKey(
        get_user_model(),
        blank=True,
        null=True,
        on_delete=models.DO_NOTHING,
        verbose_name="auteur",
        related_name="blog_posts",
    )
    tags = models.ManyToManyField(BlogTag, blank=True, verbose_name="étiquettes")

    creation_date = models.DateTimeField(auto_now_add=True)
    modification_date = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "article de blog"
        verbose_name_plural = "articles de blog"
        ordering = ["-display_date"]

    def __str__(self):
        return f'Blog post "{self.title}"'

    def save(self, *args, **kwargs):
        self.body = sanitize_html(self.body)
        super().save(*args, **kwargs)

    @property
    def url_path(self):
        return f"/blog/{self.id}"
