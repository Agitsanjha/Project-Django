from django import forms
from .models import Tracker

class TrackerForm(forms.ModelForm):
    class Meta:
        model = Tracker
        fields = [
            'tanggal',
            'berat_badan',
            'tinggi_badan',
            'tekanan_darah_sistolik',
            'tekanan_darah_diastolik',
            'denyut_jantung',
            'laju_pernapasan',
            'gula_darah',
            'suhu_tubuh',
            'catatan',
        ]
        widgets = {
            'tanggal': forms.DateInput(attrs={'type': 'date'}),
            'catatan': forms.Textarea(attrs={'rows': 3}),
        }
