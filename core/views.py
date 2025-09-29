from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

# RAW SMTP (bypass Django email backend)
# RAW SMTP (bypass Django email backend)
import smtplib
from email.message import EmailMessage

# ==== EDIT THESE TWO LINES ====
GMAIL_USER = "dev.rameshparajuli@gmail.com"       # the SAME Gmail you created the App Password for
GMAIL_APP_PASSWORD = "rtsbxwbpyrkxrwhp"  # 16 chars, no spaces
# ==============================

ADMIN_INBOX = "dev.rameshparajuli@gmail.com"  # receive submissions here

SERVICES = [
    {
        'name': 'Cataract Surgery',
        'desc': 'Advanced phacoemulsification with premium IOLs.',
        'availability': 'Mon–Fri',
        'icon': '👁️'
},
    {
        'name': 'LASIK',
        'desc': 'Laser vision correction for suitable candidates.',
        'availability': 'Tue, Thu, Sat',
        'icon': '🔬'
},
    {
        'name': 'Glaucoma Care',
        'desc': 'Screening, monitoring, and treatment plans.',
        'availability': 'Mon–Sat',
        'icon': '📈'
},
    {
        'name': 'Retina',
        'desc': 'Diabetic retinopathy & macular care.',
        'availability': 'Wed–Fri',
        'icon': '🩺'
},
    {
        'name': 'Paediatric Ophthalmology',
        'desc': 'Child‑friendly exams and treatments.',
        'availability': 'Mon, Wed',
        'icon': '🧒'
},
    {
        'name': 'Emergency Eye Care',
        'desc': 'Same‑day urgent consultations.',
        'availability': 'Daily',
        'icon': '🚑'
},
]


TEAM = [
    {'name': 'Dr. Olivia Chen', 'title': 'Consultant Ophthalmologist', 'spec': 'Cataract & Refractive', 'years': 12},
    {'name': 'Dr. Marcus Singh', 'title': 'Glaucoma Specialist', 'spec': 'Glaucoma', 'years': 10},
    {'name': 'Dr. Hannah Wright', 'title': 'Retina Surgeon', 'spec': 'Retina', 'years': 9},
    {'name': 'Dr. Aisha Malik', 'title': 'Paediatric Ophthalmologist', 'spec': 'Paediatrics', 'years': 8},
]


FACILITIES = [
    {'name': 'Excimer Laser Suite', 'rating': 5, 'feature': 'Latest generation laser platform'},
    {'name': 'Telehealth Rooms', 'rating': 4, 'feature': 'Secure remote consults'},
    {'name': 'Multilingual Support', 'rating': 5, 'feature': 'Nepali, Hindi, Mandarin, Arabic'},
    {'name': 'On‑site Diagnostics', 'rating': 5, 'feature': 'OCT, Topography, Visual Fields'},
]


def home(request):
    return render(request, 'core/home.html')


def services(request):
    return render(request, 'core/services.html', {'services': SERVICES})


def team(request):
    return render(request, 'core/team.html', {'team': TEAM})


def facilities(request):
    return render(request, 'core/facilities.html', {'facilities': FACILITIES})







def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            user_email = form.cleaned_data["email"]
            user_name  = form.cleaned_data["name"]
            subject    = form.cleaned_data["subject"]
            message    = form.cleaned_data["message"]

            # Build the email that goes to your admin inbox
            body_admin = f"Name: {user_name}\nEmail: {user_email}\n\n{message}"

            # Construct MIME email
            msg = EmailMessage()
            msg["Subject"] = f"[Appointment/Enquiry] {subject}"
            # IMPORTANT: From must be the SAME Gmail you authenticate with
            msg["From"] = f"Sydney Eye Care <{GMAIL_USER}>"
            msg["To"] = ADMIN_INBOX
            msg["Reply-To"] = user_email
            msg.set_content(body_admin)

            try:
                # Use SSL port 465 (very reliable)
                with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
                    # AUTH happens here with your App Password
                    server.login(GMAIL_USER, GMAIL_APP_PASSWORD)
                    server.send_message(msg)

                messages.success(request, "Thank you! Your message has been sent.")
            except Exception as e:
                # If there is an auth error, you'll see it here.
                print("EMAIL ERROR (raw SMTP):", repr(e))
                messages.error(request, "Could not send email. Please try again later.")
            return redirect("contact")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ContactForm()
    return render(request, "core/contact.html", {"form": form})