from django.contrib import admin
from . import models as m
admin.site.site_header="Admin Website SMA Muhammadiyah PK Kottabarat"
def daftar(model,cols,search,**extra):
    admin.site.register(model,type("A",(admin.ModelAdmin,),dict(list_display=cols,search_fields=search,**extra)))
daftar(m.Pengurus,["nama","jabatan","periode","urutan"],["nama"])
daftar(m.Layanan,["nama","urutan"],["nama"],prepopulated_fields={"slug":("nama",)})
daftar(m.Berita,["judul","status","tanggal_terbit"],["judul","isi"],list_filter=["status"],date_hierarchy="tanggal_terbit",prepopulated_fields={"slug":("judul",)})
daftar(m.Agenda,["nama","waktu_mulai","tempat"],["nama"],list_filter=["waktu_mulai"])
daftar(m.Tautan,["nama","url","urutan"],["nama"])
daftar(m.Profil,["nama","jenis","telepon"],["nama"],has_add_permission=lambda self,r:not m.Profil.objects.exists(),has_delete_permission=lambda self,r,o=None:False)
daftar(m.Pesan,["subjek","nama","waktu_kirim","sudah_dibaca"],["subjek","nama"],list_filter=["sudah_dibaca"],has_add_permission=lambda self,r:False,has_change_permission=lambda self,r,o=None:False)
