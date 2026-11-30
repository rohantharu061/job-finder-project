from django.core.mail import send_mail


def notify_employer_new_application(application):
    to = application.job.company.user.email
    if not to:
        return
    send_mail(
        subject=f'New application: {application.job.title}',
        message=f'{application.student.full_name} applied for "{application.job.title}".\n'
                f'Log in to your dashboard to review the application.',
        from_email=None,            # uses DEFAULT_FROM_EMAIL
        recipient_list=[to],
        fail_silently=True,
    )


def notify_student_status_change(application):
    to = application.student.user.email
    if not to:
        return
    send_mail(
        subject=f'Application update: {application.job.title}',
        message=f'Your application for "{application.job.title}" at '
                f'{application.job.company.company_name} is now: '
                f'{application.get_status_display()}.',
        from_email=None,
        recipient_list=[to],
        fail_silently=True,
    )