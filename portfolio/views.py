from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import ContactForm


PROFILE = {
    "name": "Sarathi M",
    "title": "Python & Django Backend Developer (Fresher)",
    "phone": "9500567620",
    "email": "sarathiradhamani@gmail.com",
    "linkedin": "https://linkedin.com/in/sarathim2002",
    "github": "https://github.com/Sarathi0001/",
    "summary": (
        "Motivated Python and Django Backend Developer (Fresher) with strong hands-on "
        "experience in building backend web applications using Django Framework. "
        "Proficient in implementing authentication and authorization, CRUD operations, "
        "and managing database-driven backend logic. Passionate about writing clean, "
        "efficient, and scalable code through academic and personal projects."
    ),
    "skills": {
        "Programming Languages": ["Python", "JavaScript"],
        "Backend Frameworks": ["Django"],
        "Frontend Technologies": ["HTML5", "CSS3", "Bootstrap"],
        "Databases": ["MySQL", "MSSQL"],
        "Tools & Version Control": ["Git", "GitHub"],
    },
    "projects": [
        {
            "name": "Billing Management System",
            "stack": "Django, MySQL",
            "highlights": [
                "Built backend billing system to manage invoices, payments, customers, and product catalogs",
                "Implemented CRUD operations and role-based authentication/authorization",
                "Designed relational schema and improved query performance with validation and error handling",
            ],
            "github": "https://github.com/Sarathi0001/Saran-Redimates",
        },
        {
            "name": "Travel Booking Website",
            "stack": "HTML, CSS, JavaScript",
            "highlights": [
                "Designed responsive landing pages and navigation",
                "Added interactive UI components for better UX",
            ],
            "github": "https://github.com/Sarathi0001/FRONT-END---HTML-CSS-JS",
        },
        {
            "name": "DP Food Court Website",
            "stack": "HTML, CSS, JavaScript",
            "highlights": [
                "Built responsive sections for menus, reviews, and banners",
                "Used JavaScript for dynamic content and interaction",
            ],
            "github": "https://github.com/Sarathi0001/FRONT-END---HTML-CSS-JS",
        },
    ],
    "certifications": [
        "Python Full Stack Development — Kaashiv Info Tech",
        "Frontend Development (HTML, CSS, JavaScript) — DP Codes",
    ],
    "education": [
        {
            "degree": "B.E – Computer Science Engineering",
            "school": "Mahendra Institute of Engineering and Technology, Namakkal",
            "year": "2023",
        },
        {"degree": "HSC", "school": "Government Higher Secondary School, Pannapatty", "year": "2019"},
        {"degree": "SSLC", "school": "Government High School, Sarkkaraichettipatty", "year": "2017"},
    ],
    "resume_file": "resume/SARATHI_RESUME.pdf",
}


def home(request):
    return render(
        request,
        "portfolio/home.html",
        {"profile": PROFILE, "form": ContactForm(), "next_url": "/#contact"},
    )


def projects(request):
    return render(request, "portfolio/projects.html", {"profile": PROFILE})


def resume(request):
    return render(request, "portfolio/resume.html", {"profile": PROFILE})


def contact(request):
    next_url = request.GET.get("next", "")
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            cleaned = form.cleaned_data

            subject = f"[Portfolio] {cleaned['subject']}"
            sent_at = timezone.now().strftime("%Y-%m-%d %H:%M:%S %Z")
            ip = request.META.get("HTTP_X_FORWARDED_FOR", "").split(",")[0].strip() or request.META.get(
                "REMOTE_ADDR", ""
            )
            user_agent = request.META.get("HTTP_USER_AGENT", "")
            page = request.build_absolute_uri()

            body = "\n".join(
                [
                    "New message from your portfolio contact form",
                    "",
                    f"Name: {cleaned['name']}",
                    f"Email: {cleaned['email']}",
                    f"Subject: {cleaned['subject']}",
                    "",
                    "Message:",
                    cleaned["message"],
                    "",
                    "---",
                    f"Sent at: {sent_at}",
                    f"From page: {page}",
                    f"IP: {ip}",
                    f"User-Agent: {user_agent}",
                ]
            )

            # Use your authenticated SMTP sender address as From, and set Reply-To
            # to the visitor so you can reply directly.
            from_email = getattr(settings, "EMAIL_HOST_USER", "") or settings.CONTACT_TO_EMAIL
            to_email = settings.CONTACT_TO_EMAIL

            owner_email = EmailMessage(
                subject=subject,
                body=body,
                from_email=from_email,
                to=[to_email],
                reply_to=[cleaned["email"]],
            )
            owner_email.send(fail_silently=False)

            # Optional: send an acknowledgement to the visitor.
            ack_subject = "Thanks — I received your message"
            ack_body = "\n".join(
                [
                    f"Hi {cleaned['name']},",
                    "",
                    "Thanks for reaching out. I received your message and will get back to you soon.",
                    "",
                    "---",
                    "Your message:",
                    cleaned["message"],
                ]
            )
            ack_email = EmailMessage(
                subject=ack_subject,
                body=ack_body,
                from_email=from_email,
                to=[cleaned["email"]],
            )
            ack_email.send(fail_silently=True)

            messages.success(request, "Thanks! Your message has been sent.")
            if next_url:
                return redirect(next_url)
            return redirect("contact")
        messages.error(request, "Please correct the errors below.")
    else:
        form = ContactForm()

    return render(
        request,
        "portfolio/contact.html",
        {"profile": PROFILE, "form": form, "next_url": next_url, "show_back": True},
    )
