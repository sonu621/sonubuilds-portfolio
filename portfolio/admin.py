from django.contrib import admin

from .models import (
    Hero,
    About,
    Skill,
    Project,
    ProjectImage,
    SocialLink,
    ContactInfo,
    ContactMessage,
    Resume,
    SEO,
)


# ======================================================
# Hero
# ======================================================

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "designation",
        "is_active",
        "updated_at",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "first_name",
        "last_name",
        "designation",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


# ======================================================
# About
# ======================================================

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "experience",
        "completed_projects",
        "happy_clients",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


# ======================================================
# Skills
# ======================================================

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "percentage",
        "order",
    )

    list_filter = (
        "category",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "order",
    )

    list_editable = (
        "percentage",
        "order",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


# ======================================================
# Project Images Inline
# ======================================================

class ProjectImageInline(admin.TabularInline):

    model = ProjectImage

    extra = 1

    ordering = ("order",)


# ======================================================
# Projects
# ======================================================

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "category",
        "status",
        "featured",
        "is_active",
        "order",
        "updated_at",
    )

    list_filter = (
        "status",
        "featured",
        "is_active",
    )

    search_fields = (
        "title",
        "category",
        "tech_stack",
    )

    ordering = (
        "order",
    )

    list_editable = (
        "featured",
        "is_active",
        "order",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = [
        ProjectImageInline,
    ]


# ======================================================
# Social Links
# ======================================================

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):

    list_display = (
        "platform",
        "url",
        "order",
    )

    ordering = (
        "order",
    )

    list_editable = (
        "order",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


# ======================================================
# Contact Information
# ======================================================

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):

    list_display = (
        "email",
        "phone",
        "location",
        "availability",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


# ======================================================
# Contact Messages
# ======================================================

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "subject",
        "created_at",
        "is_read",
    )

    list_filter = (
        "is_read",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
    )

    list_editable = (
        "is_read",
    )

    readonly_fields = (
        "created_at",
    )

    ordering = (
        "-created_at",
    )


# ======================================================
# Resume
# ======================================================

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "updated_at",
    )

    readonly_fields = (
        "updated_at",
    )


# ======================================================
# SEO
# ======================================================

@admin.register(SEO)
class SEOAdmin(admin.ModelAdmin):

    list_display = (
        "page_title",
    )