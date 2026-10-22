from django.urls import path
from . import views
from .feeds import LatestPostsFeed

app_name = 'blog'

urlpatterns = [
    path('', views.PostListView.as_view(), name='post_list'),
    path('tag/<str:tag_slug>/', views.PostByTagView.as_view(), name='post_list_by_tag'),
    path('search/', views.PostSearchView.as_view(), name='post_search'),
    path('<int:year>/<int:month>/<int:day>/<str:post_slug>',
         views.PostDetailView.as_view(), name='post_detail'),
    path('<int:post_id>/comment/', views.CommentCreateView.as_view(), name='post_comment'),
    path('feed/', LatestPostsFeed(), name='post_feed')
]
