from django.urls import include, path  # type: ignore
from rest_framework import routers  # type: ignore

from api.v1 import views

router_v1 = routers.DefaultRouter()
router_v1.register('posts', views.PostViewSet, basename='posts')
router_v1.register('groups', views.GroupViewSet, basename='groups')
router_v1.register('follow', views.FollowViewSet, basename='follow')
router_v1.register(
    r'posts/(?P<post_id>\d+)/comments',
    views.CommentViewSet,
    basename='comments',
)

urlpatterns = [
    path('', include(router_v1.urls)),
    path('', include('djoser.urls.jwt')),
]
