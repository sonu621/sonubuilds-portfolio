from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Hero Model
class Hero(models.Model):

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    designation = models.CharField(max_length=200)
    short_description = models.TextField()
    profile_image = models.ImageField(upload_to="hero/")
    profile_image_alt = models.CharField(max_length=150, blank=True)
    resume = models.FileField(upload_to="resume/")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Hero"
        verbose_name_plural = "Hero"

# About Model
class About(models.Model):

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=250, blank=True)
    description = models.TextField()
    description_two = models.TextField(blank=True, help_text="Second paragraph shown below the main description.")
    image = models.ImageField(upload_to="about/")
    image_alt = models.CharField(max_length=150, blank=True)
    experience = models.PositiveIntegerField()
    completed_projects = models.PositiveIntegerField()
    happy_clients = models.PositiveIntegerField()
    display_order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def experience_text(self):
        return f"{self.experience}+ Years"

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "About"
        verbose_name_plural = "About"

# Skill Model
class Skill(models.Model):

    class Category(models.TextChoices):
        FRONTEND = "Frontend", "Frontend"
        BACKEND = "Backend", "Backend"
        DATABASE = "Database", "Database"
        TOOLS = "Tools", "Tools"

    name = models.CharField(max_length=80)
    icon_class = models.CharField(max_length=120)
    skill_type = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    percentage = models.PositiveIntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ]
    )
    category = models.CharField(
        max_length=30,
        choices=Category.choices,
    )
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "Skill"
        verbose_name_plural = "Skills"

    def __str__(self):
        return self.name

# Project Model
class Project(models.Model):

    class Status(models.TextChoices):
        COMPLETED = "Completed", "Completed"
        IN_PROGRESS = "In Progress", "In Progress"
        IN_DEVELOPMENT = "In Development", "In Development"

    title = models.CharField( max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    short_description = models.CharField(max_length=250)
    description = models.TextField()
    cover_image = models.ImageField(upload_to="projects/")
    image_alt = models.CharField(max_length=150, blank=True)
    github = models.URLField(blank=True)
    live_demo = models.URLField(blank=True)
    tech_stack = models.CharField(max_length=300,help_text="Separate technologies with commas.")
    status = models.CharField(
        max_length=30,
        choices=Status.choices,
        default=Status.IN_DEVELOPMENT
    )
    featured = models.BooleanField(default=True)
    is_active = models.BooleanField( default=True)
    order = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "Project"
        verbose_name_plural = "Projects"

    @property
    def tech_stack_list(self):
        return [tech.strip() for tech in self.tech_stack.split(",")]

    def __str__(self):
        return self.title

# Project images
class ProjectImage(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to="projects/gallery/")
    image_alt = models.CharField(max_length=150, blank=True)
    order = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "Project Image"
        verbose_name_plural = "Project Images"

    def __str__(self):
        return f"{self.project.title} - Image {self.order}"

# Social Links
class SocialLink(models.Model):

    class Platform(models.TextChoices):
        LINKEDIN = "LinkedIn", "LinkedIn"
        GITHUB = "GitHub", "GitHub"
        INSTAGRAM = "Instagram", "Instagram"
        TWITTER = "Twitter", "Twitter"
        FACEBOOK = "Facebook", "Facebook"

    platform = models.CharField(max_length=50,choices=Platform.choices)
    url = models.URLField()
    icon = models.CharField(max_length=80, help_text="Example: devicon-github-original or fab fa-linkedin")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "Social Link"
        verbose_name_plural = "Social Links"

    def __str__(self):
        return self.platform

# Contact Information
class ContactInfo(models.Model):

    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=250)
    location = models.CharField(max_length=100)
    availability = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Contact Information"
        verbose_name_plural = "Contact Information"

    def __str__(self):
        return self.email

# Contact Messages
class ContactMessage(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.name} - {self.subject}"

# Resume Messages
class Resume(models.Model):

    title = models.CharField( max_length=100)
    resume = models.FileField(upload_to="resume/")
    downloads = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = "Resume"
        verbose_name_plural = "Resumes"

    def __str__(self):
        return self.title

# SEO Messages
class SEO(models.Model):

    page_title = models.CharField(max_length=150)
    meta_description = models.TextField()
    meta_keywords = models.CharField(max_length=300, blank=True)
    og_title = models.CharField(max_length=150)
    og_description = models.TextField()
    og_image = models.ImageField(upload_to="seo/")
    favicon = models.ImageField(upload_to="seo/")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "SEO Settings"
        verbose_name_plural = "SEO Settings"

    def __str__(self):
        return self.page_title