from django.db import models as m
from django.utils import timezone
from django.utils.text import slugify
C=lambda **k:m.CharField(max_length=200,**k)
T=lambda **k:m.TextField(blank=True,**k)
I=lambda:m.ImageField(upload_to="gambar/",blank=True)
class Profil(m.Model):
    nama=C(); nama_singkat=C()
    jenis=C(choices=[(x,x) for x in ["PRM","AUM pendidikan","AUM kesehatan","AUM sosial","AUM ekonomi","AUM lainnya"]])
    organisasi_induk=C(blank=True); tagline=C(blank=True)
    tentang=T(); sejarah=T(); visi=T(); misi=T(); alamat=T()
    telepon=C(blank=True); email=m.EmailField(blank=True); jam_layanan=C(blank=True); hero=I()
    angka1_label=C(blank=True); angka1_nilai=C(blank=True); angka2_label=C(blank=True); angka2_nilai=C(blank=True); angka3_label=C(blank=True); angka3_nilai=C(blank=True)
    def save(self,*a,**k): self.pk=1; super().save(*a,**k)
    def __str__(self): return self.nama
class Urut(m.Model):
    urutan=m.PositiveIntegerField(default=0)
    class Meta: abstract=True; ordering=["urutan","id"]
class Pengurus(Urut):
    nama=C(); jabatan=C(); periode=C(blank=True); foto=I()
    def __str__(self): return self.nama
class Slugged:
    def buat_slug(self,teks):
        if not self.slug:
            dasar=slugify(teks)[:180] or "item"; s=dasar; n=2
            while type(self).objects.filter(slug=s).exists(): s=f"{dasar}-{n}"; n+=1
            self.slug=s
class Layanan(Slugged,Urut):
    nama=C(); slug=m.SlugField(max_length=200,unique=True,blank=True); ringkasan=T(); deskripsi=T(); gambar=I()
    def save(self,*a,**k): self.buat_slug(self.nama); super().save(*a,**k)
    def __str__(self): return self.nama
class BeritaQS(m.QuerySet):
    def terbit(self): return self.filter(status="terbit",tanggal_terbit__lte=timezone.now())
class Berita(Slugged,m.Model):
    judul=C(); slug=m.SlugField(max_length=200,unique=True,blank=True); ringkasan=T(); isi=m.TextField(); sampul=I()
    tanggal_terbit=m.DateTimeField(default=timezone.now)
    status=C(choices=[("draf","Draf"),("terbit","Terbit")],default="draf")
    objects=BeritaQS.as_manager()
    class Meta: ordering=["-tanggal_terbit"]
    def save(self,*a,**k): self.buat_slug(self.judul); super().save(*a,**k)
    def __str__(self): return self.judul
class Agenda(m.Model):
    nama=C(); waktu_mulai=m.DateTimeField(); tempat=C(); keterangan=T()
    def __str__(self): return self.nama
class Pesan(m.Model):
    nama=C(); email=m.EmailField(); subjek=C(); pesan=m.TextField()
    waktu_kirim=m.DateTimeField(auto_now_add=True); sudah_dibaca=m.BooleanField(default=False)
    class Meta: ordering=["-waktu_kirim"]
    def __str__(self): return self.subjek
class Tautan(Urut):
    nama=C(); url=m.URLField()
    def __str__(self): return self.nama
