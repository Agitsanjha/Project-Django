from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Tracker(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="tracker_kesehatan",
        help_text="Pengguna yang memiliki data tracker ini"
    )
    tanggal = models.DateField(
        default=timezone.now,  # user bisa pilih tanggal, default = hari ini
        help_text="Tanggal pencatatan"
    )
    berat_badan = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Berat badan dalam kilogram"
    )
    tinggi_badan = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Tinggi badan dalam sentimeter"
    )
    tekanan_darah_sistolik = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Tekanan darah sistolik (mmHg)"
    )
    tekanan_darah_diastolik = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Tekanan darah diastolik (mmHg)"
    )
    denyut_jantung = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Denyut jantung (bpm)"
    )
    laju_pernapasan = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Laju pernapasan (napas per menit)"
    )
    gula_darah = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Kadar gula darah (mg/dL)"
    )
    suhu_tubuh = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        null=True,
        blank=True,
        help_text="Suhu tubuh (°C)"
    )
    catatan = models.TextField(
        blank=True,
        help_text="Catatan tambahan terkait kesehatan"
    )

    class Meta:
        verbose_name = "Tracker Kesehatan"
        verbose_name_plural = "Tracker Kesehatan"
        ordering = ["-tanggal", "-id"]  # data terbaru muncul di atas

    def __str__(self):
        return f"{self.user.username} - {self.tanggal}"
