from django.contrib import messages
from django.shortcuts import redirect, render

from .models import (About, ContactInfo, ContactMessage, Hero, Project, SEO, Skill, SocialLink,)


def home(request):
    # Handle Contact Form
    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and subject and message:

            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )

            messages.success(
                request,
                "Your message has been sent successfully. I'll get back to you soon!"
            )

            return redirect("home")

        messages.error(
            request,
            "Please fill in all required fields."
        )

        return redirect("home")

    context = {
        "hero": Hero.objects.filter(is_active=True).first(),
        "about": About.objects.filter(is_active=True).first(),
        "skills": Skill.objects.filter(is_active=True),
        "projects": Project.objects.filter(
            featured=True,
            is_active=True,
        ),
        "socials": SocialLink.objects.all(),
        "contact": ContactInfo.objects.first(),
        "seo": SEO.objects.first(),
    }

    return render(request, "home.html", context)