# Django Portfolio (Sarathi M)

## Run locally

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Contact form email setup

By default, the contact form uses Django's **console email backend**, so emails print in the terminal.

To send real emails via SMTP, set these environment variables (PowerShell example):

```powershell
$env:DJANGO_EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend"
$env:DJANGO_EMAIL_HOST="smtp.gmail.com"
$env:DJANGO_EMAIL_PORT="587"
$env:DJANGO_EMAIL_USE_TLS="true"
$env:DJANGO_EMAIL_HOST_USER="sarathiradhamani@gmail.com"
$env:DJANGO_EMAIL_HOST_PASSWORD="YOUR_APP_PASSWORD"
```

Notes for Gmail:
- Use an **App Password** (recommended) rather than your normal password.

The recipient email is:
- `DJANGO_CONTACT_TO_EMAIL` (defaults to `sarathiradhamani@gmail.com`)

