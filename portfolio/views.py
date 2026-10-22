from django.shortcuts import render
from django.views import View
from .models import Profile, Group, Biography, SocialMedia, Experience, Education, Skill, Language
#-------------------------------------------------------------------------------------------------------

class PortfolioView(View):
    template_name = "home/index.html"
    
    def get(self, request):
        self.object = self.get_object(queryset=Publisher.objects.all())
        return True
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['Profile'] = self.object
        return context
    
    def get_queryset(self):
        return self.object.book.all()