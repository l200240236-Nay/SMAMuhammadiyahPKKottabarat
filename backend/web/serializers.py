from rest_framework import serializers as s
from . import models as m
def buat(model,fields="__all__",ro=()):
    meta=type("Meta",(),{"model":model,"fields":fields,"read_only_fields":ro})
    return type(model.__name__+"S",(s.ModelSerializer,),{"Meta":meta})
ProfilS,PengurusS,LayananS,BeritaS,AgendaS,TautanS=[buat(x) for x in (m.Profil,m.Pengurus,m.Layanan,m.Berita,m.Agenda,m.Tautan)]
class PesanS(s.ModelSerializer):
    class Meta: model=m.Pesan; fields="__all__"; read_only_fields=["sudah_dibaca"]
    def validate_pesan(self,v):
        if len(v.strip())<20: raise s.ValidationError("Pesan minimal 20 karakter.")
        return v
