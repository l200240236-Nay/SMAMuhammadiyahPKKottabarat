from django.utils import timezone
from rest_framework import viewsets,generics,mixins,filters,permissions
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import MultiPartParser,FormParser,JSONParser
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from . import models as m,serializers as s
class IsStaf(permissions.BasePermission):
    def has_permission(self,req,view): return bool(req.user.is_authenticated and req.user.is_staff)
class Enam(PageNumberPagination): page_size=6
class ProfilView(generics.RetrieveAPIView):
    serializer_class=s.ProfilS
    def get_object(self): return generics.get_object_or_404(m.Profil)
class PesanView(generics.CreateAPIView):
    serializer_class=s.PesanS; authentication_classes=[]; throttle_classes=[ScopedRateThrottle]; throttle_scope="pesan"
class PengurusVS(viewsets.ReadOnlyModelViewSet): queryset=m.Pengurus.objects.all(); serializer_class=s.PengurusS
class LayananVS(viewsets.ReadOnlyModelViewSet): queryset=m.Layanan.objects.all(); serializer_class=s.LayananS; lookup_field="slug"
class TautanVS(viewsets.ReadOnlyModelViewSet): queryset=m.Tautan.objects.all(); serializer_class=s.TautanS
class BeritaVS(viewsets.ReadOnlyModelViewSet):
    serializer_class=s.BeritaS; lookup_field="slug"; pagination_class=Enam
    filter_backends=[filters.SearchFilter]; search_fields=["judul","isi"]
    def get_queryset(self): return m.Berita.objects.terbit()
class AgendaVS(viewsets.ReadOnlyModelViewSet):
    serializer_class=s.AgendaS
    def get_queryset(self):
        q=m.Agenda.objects.all(); w=self.request.query_params.get("waktu")
        if w=="akan-datang": return q.filter(waktu_mulai__gte=timezone.now()).order_by("waktu_mulai")
        if w=="selesai": return q.filter(waktu_mulai__lt=timezone.now()).order_by("-waktu_mulai")
        return q.order_by("waktu_mulai")
class KelolaBeritaVS(viewsets.ModelViewSet):
    queryset=m.Berita.objects.all(); serializer_class=s.BeritaS; permission_classes=[IsStaf]
    parser_classes=[MultiPartParser,FormParser,JSONParser]; pagination_class=Enam
class KelolaPesanVS(mixins.ListModelMixin,viewsets.GenericViewSet):
    queryset=m.Pesan.objects.all(); serializer_class=s.PesanS; permission_classes=[IsStaf]
    @action(detail=True,methods=["post"])
    def dibaca(self,request,pk=None):
        p=self.get_object(); p.sudah_dibaca=True; p.save(update_fields=["sudah_dibaca"])
        return Response(self.get_serializer(p).data)
