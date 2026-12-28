from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from drf_spectacular.views import SpectacularAPIView,SpectacularSwaggerView
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from web import views as v
r=DefaultRouter()
for p,c,b in [("pengurus",v.PengurusVS,"pengurus"),("layanan",v.LayananVS,"layanan"),("berita",v.BeritaVS,"berita"),("agenda",v.AgendaVS,"agenda"),("tautan",v.TautanVS,"tautan"),("kelola/berita",v.KelolaBeritaVS,"kelola-berita"),("kelola/pesan",v.KelolaPesanVS,"kelola-pesan")]:
    r.register(p,c,basename=b)
urlpatterns=[path("admin/",admin.site.urls),path("api/profil/",v.ProfilView.as_view()),path("api/pesan/",v.PesanView.as_view()),path("api/auth/token/",TokenObtainPairView.as_view()),path("api/auth/token/refresh/",TokenRefreshView.as_view()),path("api/schema/",SpectacularAPIView.as_view(),name="schema"),path("api/docs/",SpectacularSwaggerView.as_view(url_name="schema")),path("api/",include(r.urls))]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
