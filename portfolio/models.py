from django.db import models


class Profile(models.Model):
    f_name = models.CharField(max_length=100)
    l_name = models.TextField()
    image = models.ImageField(upload_to='portfolio/')
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    def get_name(self):
        return f"{self.f_name} {self.l_name}"
        
    def __str__(self):
        return self.get_name()


class Group(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    description = models.TextField()
    active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title


class Image(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='portfolio/')
    
    def __str__(self):
        return self.title


class Biography(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    about = models.TextField()

    def __str__(self):
        return f"{self.group.title}'s Biography"


class SocialMedia(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    url = models.URLField(blank=True)
    icon = models.ImageField(upload_to='portfolio/icons/', blank=True)
    icon_svg_code = models.TextField(blank=True)
    
    def __str__(self):
        return self.title


class Experience(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    
    icon = models.ImageField(upload_to='portfolio/icons/', blank=True)
    icon_svg_code = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.group.title}'s {self.title}"


class Skill(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    icon = models.ImageField(upload_to='portfolio/icons/', blank=True)
    icon_svg_code = models.TextField(blank=True)
    
    def __str__(self):
        return self.title


class Project(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='portfolio/')
    url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    
    def __str__(self):
        return self.title
        

class Education(models.Model):
    group = models.OneToOneField(Group, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True)
    
    icon = models.ImageField(upload_to='portfolio/icons/', blank=True)
    icon_svg_code = models.TextField(blank=True)
    
    def __str__(self):
        return self.title