from datetime import timedelta
from django.contrib.auth.models import User
from django.core.cache import cache
from django.utils import timezone
from rest_framework.test import APITestCase
from .models import *
class ApiTest(APITestCase):
    def setUp(self): cache.clear()
    def test_publik_200(self):
        Profil.objects.create(nama="a",nama_singkat="a",jenis="PRM")
        for p in ["profil","pengurus","layanan","berita","agenda","tautan"]:
            self.assertEqual(self.client.get(f"/api/{p}/").status_code,200)
    def test_draf_dan_masa_depan_404(self):
        for b in [Berita.objects.create(judul="x",isi="y"),Berita.objects.create(judul="x",isi="y",status="terbit",tanggal_terbit=timezone.now()+timedelta(1))]:
            self.assertEqual(self.client.get(f"/api/berita/{b.slug}/").status_code,404)
        self.assertEqual(self.client.get("/api/berita/").data["count"],0)
    def kirim(self,isi): return self.client.post("/api/pesan/",{"nama":"a","email":"a@b.id","subjek":"s","pesan":isi})
    def test_pesan_valid(self):
        self.assertEqual(self.kirim("p"*25).status_code,201); self.assertEqual(Pesan.objects.count(),1)
    def test_pesan_invalid(self): self.assertEqual(self.kirim("pendek").status_code,400)
    def test_tanpa_token_401(self): self.assertEqual(self.client.get("/api/kelola/berita/").status_code,401)
    def test_staf_201_nonstaf_403(self):
        for staf,kode in [(True,201),(False,403)]:
            User.objects.create_user(f"u{kode}",password="rahasia-uji",is_staff=staf)
            t=self.client.post("/api/auth/token/",{"username":f"u{kode}","password":"rahasia-uji"}).data["access"]
            r=self.client.post("/api/kelola/berita/",{"judul":"j","isi":"i"},HTTP_AUTHORIZATION=f"Bearer {t}")
            self.assertEqual(r.status_code,kode)
