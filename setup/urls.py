from django.contrib import admin
from django.urls import include, path, re_path
from escola.views import EstudanteViewSet, CursoViewSet, MatriculaViewSet
from rest_framework import routers, permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

router = routers.DefaultRouter()
router.register('estudantes', EstudanteViewSet, basename='Estudantes')
router.register('cursos', CursoViewSet, basename='Cursos')
router.register('matriculas', MatriculaViewSet, basename='Matriculas')

schema_view = get_schema_view(
    openapi.Info(
        title="Minha API",
        default_version='v1',
        description="Documentação da API",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # rotas que já existiam (NÃO apaga isso)
    path('admin/', admin.site.urls),
    path('', include(router.urls)),

    # swagger e redoc (só adiciona isso aqui)
    re_path(r'^swagger/$', schema_view.with_ui('swagger', cache_timeout=0), name='swagger'),
    re_path(r'^redoc/$', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),
]