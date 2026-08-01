from django.contrib import admin
from .models import (
    Profile, Group, Image, Biography, SocialMedia,
    Experience, Skill, Project, Education,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['f_name', 'l_name', 'email', 'phone']
    search_fields = ['f_name', 'l_name', 'email', 'phone']


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ['title', 'profile', 'active']
    list_filter = ['active']
    search_fields = ['title', 'profile__f_name', 'profile__l_name']
    list_select_related = ['profile']


@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'group']
    search_fields = ['title', 'group__title']


@admin.register(Biography)
class BiographyAdmin(admin.ModelAdmin):
    list_display = ['group']
    search_fields = ['group__title']


@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display = ['title', 'group', 'url']
    search_fields = ['title', 'group__title', 'url']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'group', 'start_date', 'end_date']
    list_filter = ['start_date', 'end_date']
    search_fields = ['title', 'company', 'group__title']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['title', 'group']
    search_fields = ['title', 'group__title', 'description']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'group', 'url']
    search_fields = ['title', 'group__title', 'url', 'github_url']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['title', 'institution', 'group', 'start_date', 'end_date']
    list_filter = ['start_date', 'end_date']
    search_fields = ['title', 'institution', 'group__title']
