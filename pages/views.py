from django.shortcuts import render
from blog.models import Post
from portfolio.models import Biography, Education, Experience, Profile, Project, Skill


def index(request):
    posts = Post.objects.all()
    context = get_portfolio_context()
    context["articles"] = posts
    return render(request, "home/index.html", context)

def about(request):
    return render(request, "about/about.html", get_portfolio_context())

def skills(request):
    return render(request, "skills/skills.html", get_portfolio_context())

def experiences(request):
    return render(request, "experiences/experiences.html", get_portfolio_context())


def get_portfolio_context():
    profile = Profile.objects.select_related().first()
    biographies = Biography.objects.select_related("group")
    return {
        "profile": profile,
        "biography": biographies.filter(group__active=True).first() or biographies.first(),
        "projects": Project.objects.select_related("group").filter(group__active=True),
        "experiences": Experience.objects.select_related("group").filter(group__active=True).order_by("-start_date"),
        "skills": Skill.objects.select_related("group").filter(group__active=True),
        "educations": Education.objects.select_related("group").filter(group__active=True).order_by("-start_date"),
    }