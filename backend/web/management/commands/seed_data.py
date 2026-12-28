from django.core.management.base import BaseCommand
from web.models import *
class Command(BaseCommand):
    def handle(self,*a,**k):
        Profil.objects.update_or_create(pk=1,defaults=dict(
          nama="SMA Muhammadiyah Program Khusus Kottabarat Surakarta",nama_singkat="SMA Muh PK Kottabarat",jenis="AUM pendidikan",
          tagline="Scholarly & Humanity",tentang="Sekolah yang bertujuan mencetak generasi ulul albab, dengan pendidikan berbasis IT dan nilai Al-Islam Kemuhammadiyahan.",
          sejarah="belum tersedia",alamat="belum tersedia",telepon="(0271) 7462587",email="smamuhpk@gmail.com",
          visi="Unggul dalam ketauhidan dan keilmuan dengan kualifikasi ulul albab",
          misi="Mewujudkan aktualisasi nilai-nilai Islam secara kaffah\nMenyelenggarakan akselerasi mutu pendidikan yang dapat berkorelasi dengan perguruan tinggi\nMengembangkan model pembelajaran yang dapat melayani gaya belajar siswa\nMengintegrasikan nilai-nilai syariah dengan disiplin ilmu yang dikembangkan",
          angka1_label="Akreditasi",angka1_nilai="A",angka2_label="Ranking provinsi",angka2_nilai="6",angka3_label="Ranking nasional",angka3_nilai="78"))
        Pengurus.objects.get_or_create(nama="Upik Mairina, S.Pd",defaults={"jabatan":"Kepala Sekolah"})
        for i,(n,r) in enumerate([("Live In Society","Program kelas 10 untuk mendidik siswa menjadi problem solver di masyarakat."),("Sit In University","Program kelas 11 untuk mengenalkan langsung iklim universitas."),("Sukses UMPT & Karir","Pendampingan siswa kelas 12 menuju perguruan tinggi yang diminati.")]):
            Layanan.objects.get_or_create(nama=n,defaults=dict(ringkasan=r,deskripsi=r,urutan=i))
        Tautan.objects.get_or_create(url="https://muhammadiyah.or.id/",defaults={"nama":"PP Muhammadiyah"})
