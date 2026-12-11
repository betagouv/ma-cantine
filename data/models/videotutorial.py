from ckeditor_uploader.fields import RichTextUploadingField
from django.db import models

from common.utils.utils import sanitize_html
from data.fields import ChoiceArrayField


class VideoTutorialCategory(models.TextChoices):
    TECHNICAL = "technical", "Technique"
    TRANSITION = "transition", "Transition alimentaire"
    PROFILE = "profile", "Je suis..."


class VideoTutorial(models.Model):
    title = models.TextField(verbose_name="titre")
    description = models.TextField(verbose_name="description")
    published = models.BooleanField(default=False, verbose_name="publié")
    video = models.FileField(verbose_name="vidéo", upload_to="videos/")
    subtitles = models.FileField(null=True, blank=True, verbose_name="sous-titres", upload_to="subtitles/")
    transcription = RichTextUploadingField(null=True, blank=True, verbose_name="transcription")
    categories = ChoiceArrayField(
        base_field=models.CharField(max_length=255, choices=VideoTutorialCategory.choices),
        blank=True,
        null=True,
        size=None,
        verbose_name="catégorie",
    )
    thumbnail = models.ImageField(null=True, blank=True, verbose_name="aperçu")

    creation_date = models.DateTimeField(auto_now_add=True)
    modification_date = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "tutoriel vidéo"
        verbose_name_plural = "tutoriels vidéo"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.transcription = sanitize_html(self.transcription)
        super().save(*args, **kwargs)

    @property
    def statut_accessibilite(self):
        if self.subtitles and self.transcription:
            return "✅ accessible"
        elif not self.subtitles and not self.transcription:
            return "❌ pas accessible"
        elif not self.subtitles:
            return "❌ pas sous-titré"
        elif not self.transcription:
            return "❌ pas de transcription"
