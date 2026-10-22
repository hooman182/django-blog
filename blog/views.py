from typing import Any

from django.shortcuts import get_object_or_404, render
from django.db.models import Count, Q
from django.views.generic import ListView, DetailView, CreateView
from taggit.models import Tag

from blog.forms import CommentForm
from blog.models import Comment, Post

# ---------------------------------------------------------------------------------


class PostListView(ListView):
    model = Post
    template_name = "blog/list.html"
    context_object_name = "posts"
    paginate_by = 6

    def get_queryset(self):
        queryset = Post.published.all()
        tag_slug = self.kwargs.get("tag_slug")

        if tag_slug:
            # Accept the tag slug or its raw name (the sidebar links by name).
            tag = get_object_or_404(Tag, Q(slug=tag_slug) | Q(name=tag_slug))
            queryset = queryset.filter(tags__in=[tag])
            self.tag = tag
        else:
            self.tag = None

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tags"] = Tag.objects.all()
        context["tag"] = self.tag

        return context


class PostByTagView(PostListView):
    """Archive of the published posts carrying the tag from the URL."""

    pass


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/detail.html"
    context_object_name = "post"

    def get_object(self):

        return get_object_or_404(
            Post,
            status=Post.Status.PUBLISHED,
            publish__year=self.kwargs["year"],
            publish__month=self.kwargs["month"],
            publish__day=self.kwargs["day"],
            slug=self.kwargs["post_slug"],
        )

    def get_context_data(self, **kwargs) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        post = self.object

        comments = Comment.objects.filter(active=True, post=post)

        # post_tag_ids = post.tags.values_list("id", flat=True)

        similar_posts = (
            Post.published.filter(tags__in=post.tags.all())
            .exclude(id=post.id)
            .annotate(same_tags=Count("tags"))
            .order_by("-same_tags", "publish")[:4]
        )

        context.update(
            {
                "comments": comments,
                "form": CommentForm(),
                "similar_posts": similar_posts,
            }
        )

        return context


class CommentCreateView(CreateView):
    model = Comment
    form_class = CommentForm
    template_name = "blog/comment.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["post"] = get_object_or_404(
            Post, id=self.kwargs["post_id"], status=Post.Status.PUBLISHED
        )
        return context

    def form_valid(self, form):
        post = get_object_or_404(
            Post, id=self.kwargs["post_id"], status=Post.Status.PUBLISHED
        )
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
        return render(self.request, self.template_name, {"post": post, "comment": comment})


class PostSearchView(ListView):
    template_name = "blog/list.html"
    context_object_name = "posts"
    paginate_by = 6

    def get_queryset(self):
        self.query = self.request.GET.get("query", "").strip()
        queryset = Post.published.none()

        if self.query:
            queryset = (
                Post.published.filter(
                    Q(title__icontains=self.query) | Q(body__icontains=self.query)
                )
                .distinct()
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["tags"] = Tag.objects.all()
        context["query"] = self.query

        return context
