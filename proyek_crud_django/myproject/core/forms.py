from django import forms
from .models import Alumni

class AlumniForm(forms.ModelForm):
    class Meta:
        model = Alumni
        fields = [
            'nim',
            'nama',
            'program_studi',
            'tahun_lulus',
            'pekerjaan',
            'email'
        ]
        widgets = {
            'nim': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Masukkan NIM'
            }),
            'nama': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Masukkan Nama Alumni'
            }),
            'program_studi': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Masukkan Program Studi'
            }),
            'tahun_lulus': forms.NumberInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Masukkan Tahun Lulus'
            }),
            'pekerjaan': forms.TextInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Masukkan Pekerjaan'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full p-2 border rounded',
                'placeholder': 'Masukkan Email'
            }),
        }
