import logging

from django.conf import settings
from django.db import models
from django.utils.timezone import now

from common.utils import mail as utils_mail
from data.models import Canteen

logger = logging.getLogger(__name__)


class Message(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente de validation"
        SENT = "SENT", "Envoyé"
        BLOCKED = "BLOCKED", "Bloqué"

    destination_canteen = models.ForeignKey(
        Canteen, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="destinataire"
    )
    sender_name = models.TextField(null=True, blank=True, verbose_name="nom de l'expéditeur")
    sender_email = models.TextField(verbose_name="adresse email de l'expéditeur")
    body = models.TextField(verbose_name="message")

    status = models.CharField(max_length=255, choices=Status.choices, default=Status.PENDING, verbose_name="État")

    sent_date = models.DateField(null=True, blank=True)

    creation_date = models.DateTimeField(auto_now_add=True)
    modification_date = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-creation_date"]

    def __str__(self):
        return f"Message envoyé de {self.sender_email} à {self.canteen_name}"

    @property
    def canteen_name(self):
        return self.destination_canteen.name if self.destination_canteen else "⚠️ Cantine inconnue"

    @property
    def recipients(self):
        return [user.email for user in self.destination_canteen.managers.all()] if self.destination_canteen else []

    def send(self):
        if self.status == Message.Status.SENT:
            logger.exception(f"Attempt to send an already sent message: {self.id}")
            raise Exception(f"Message already sent on {self.sent_date}")
        recipients = self.recipients
        recipients.append(settings.CONTACT_EMAIL)
        reply_to = [self.sender_email]

        context = {
            "canteen": self.canteen_name,
            "from": self.sender_email,
            "name": self.sender_name or "Une personne",
            "message": self.body,
        }

        try:
            utils_mail.send_mail(
                subject=f"Un message pour {self.canteen_name}",
                to=recipients,
                reply_to=reply_to,
                template="contact_canteen",
                context=context,
            )
            self.status = Message.Status.SENT
            self.sent_date = now()
            self.save()
        except Exception as e:
            logger.exception(f"Error sending message {self.id}:\n{e}")

    def block(self):
        if self.status == Message.Status.SENT:
            logger.exception(f"Attempt to block an already sent message: {self.id}")
            raise Exception(f"Cannot block message already sent on {self.sent_date}")
        self.status = Message.Status.BLOCKED
        self.save()
