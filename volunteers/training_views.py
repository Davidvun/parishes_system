from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.utils import timezone
from django.contrib import messages
from .models import Volunteer, TrainingMaterial, TrainingProgress
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import io

@login_required
def training_dashboard(request):
    if not request.user.is_volunteer_user():
        return redirect('dashboard')
    
    materials = TrainingMaterial.objects.filter(is_active=True)
    progress = TrainingProgress.objects.filter(user=request.user)
    completed_ids = progress.filter(completed=True).values_list('material_id', flat=True)
    
    can_generate_cert = len(completed_ids) == materials.count() and materials.count() > 0
    
    return render(request, 'volunteers/training_dashboard.html', {
        'materials': materials,
        'completed_ids': completed_ids,
        'can_generate_cert': can_generate_cert,
        'volunteer': request.user.volunteer_profile
    })

@login_required
def complete_material(request, material_id):
    material = get_object_or_404(TrainingMaterial, id=material_id)
    progress, created = TrainingProgress.objects.get_or_create(user=request.user, material=material)
    if not progress.completed:
        progress.completed = True
        progress.completed_at = timezone.now()
        progress.save()
        messages.success(request, f"Completed: {material.title}")
    return redirect('volunteers:training_dashboard')

@login_required
def generate_certificate(request):
    volunteer = request.user.volunteer_profile
    materials = TrainingMaterial.objects.filter(is_active=True)
    completed_count = TrainingProgress.objects.filter(user=request.user, completed=True).count()
    
    if completed_count < materials.count() or materials.count() == 0:
        messages.error(request, "You must complete all training materials first.")
        return redirect('volunteers:training_dashboard')

    # PDF generation with enhanced design
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    # Add a border
    p.setStrokeColorRGB(0.1, 0.3, 0.6)
    p.setLineWidth(5)
    p.rect(20, 20, width-40, height-40)
    p.setLineWidth(1)
    p.rect(30, 30, width-60, height-60)

    # Decorative header
    p.setFillColorRGB(0.1, 0.3, 0.6)
    p.setFont("Helvetica-Bold", 36)
    p.drawCentredString(width/2, height - 120, "CERTIFICATE OF COMPLETION")
    
    p.setStrokeColorRGB(0.7, 0.7, 0.7)
    p.line(100, height - 140, width - 100, height - 140)

    p.setFillColorRGB(0, 0, 0)
    p.setFont("Helvetica", 20)
    p.drawCentredString(width/2, height - 200, "This is to certify that")
    
    p.setFont("Helvetica-Bold", 32)
    p.drawCentredString(width/2, height - 260, request.user.get_full_name())
    
    p.setFont("Helvetica", 20)
    p.drawCentredString(width/2, height - 320, "has successfully completed the")
    
    p.setFillColorRGB(0.1, 0.3, 0.6)
    p.setFont("Helvetica-Bold", 24)
    p.drawCentredString(width/2, height - 360, "Catholic Church Volunteer Training")
    
    p.setFillColorRGB(0, 0, 0)
    p.setFont("Helvetica", 16)
    p.drawCentredString(width/2, height - 440, "This training qualifies the individual for volunteer service")
    p.drawCentredString(width/2, height - 465, "within the parish ministries.")

    # Signature line
    p.line(width/2 - 100, 150, width/2 + 100, 150)
    p.setFont("Helvetica", 12)
    p.drawCentredString(width/2, 135, "Parish Administrator")
    
    p.setFont("Helvetica-Oblique", 14)
    p.drawCentredString(width/2, height - 550, f"Awarded on: {timezone.now().strftime('%B %d, %Y')}")
    
    p.showPage()
    p.save()

    buffer.seek(0)
    filename = f"certificate_{request.user.username}.pdf"
    
    # Save to model
    from django.core.files.base import ContentFile
    volunteer.certificate.save(filename, ContentFile(buffer.getvalue()), save=True)
    volunteer.is_trained = True
    volunteer.save()
    
    return HttpResponse(buffer, content_type='application/pdf')
