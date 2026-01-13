from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER

def generate_event_pdf_report(event):
    """Generate a comprehensive PDF report for an event"""
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="event_report_{event.id}.pdf"'
    
    doc = SimpleDocTemplate(response, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=24, 
                                  textColor=colors.HexColor('#1e3a8a'), spaceAfter=30, alignment=TA_CENTER)
    heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=16, 
                                    textColor=colors.HexColor('#1e40af'), spaceAfter=12, spaceBefore=12)
    
    # Title
    elements.append(Paragraph(f"Event Report: {event.title}", title_style))
    elements.append(Spacer(1, 0.2*inch))
    
    # Event Details
    elements.append(Paragraph("Event Details", heading_style))
    event_data = [
        ['Event Type:', event.get_event_type_display()],
        ['Date & Time:', f"{event.start_datetime.strftime('%B %d, %Y at %I:%M %p')} - {event.end_datetime.strftime('%I:%M %p')}"],
        ['Location:', event.location],
        ['Ministry:', event.ministry.name if event.ministry else 'N/A'],
        ['Coordinator:', event.coordinator.get_full_name() if event.coordinator else 'N/A'],
    ]
    
    event_table = Table(event_data, colWidths=[2*inch, 4*inch])
    event_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e0e7ff')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    elements.append(event_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Description
    elements.append(Paragraph("Description", heading_style))
    elements.append(Paragraph(event.description or "No description provided.", styles['BodyText']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Volunteers
    elements.append(Paragraph(f"Assigned Volunteers ({event.assigned_volunteers.count()})", heading_style))
    volunteers = event.assigned_volunteers.all()
    if volunteers:
        volunteer_data = [['Name', 'Email', 'Phone']]
        for volunteer in volunteers:
            volunteer_data.append([
                volunteer.user.get_full_name(),
                volunteer.user.email,
                volunteer.user.phone or 'N/A'
            ])
        volunteer_table = Table(volunteer_data, colWidths=[2.5*inch, 2.5*inch, 1.5*inch])
        volunteer_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        elements.append(volunteer_table)
    else:
        elements.append(Paragraph("No volunteers assigned.", styles['BodyText']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Tasks
    elements.append(Paragraph(f"Tasks ({event.tasks.count()})", heading_style))
    tasks = event.tasks.all()
    if tasks:
        task_data = [['Task', 'Assigned To', 'Status', 'Due Date']]
        for task in tasks:
            task_data.append([
                task.title,
                task.assigned_to.user.get_full_name(),
                task.get_status_display(),
                task.due_date.strftime('%b %d, %Y') if task.due_date else 'N/A'
            ])
        task_table = Table(task_data, colWidths=[2*inch, 2*inch, 1.5*inch, 1*inch])
        task_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        elements.append(task_table)
    else:
        elements.append(Paragraph("No tasks assigned.", styles['BodyText']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Feedback
    elements.append(Paragraph("Volunteer Feedback", heading_style))
    feedback_list = event.feedback.all()
    if feedback_list:
        for feedback in feedback_list:
            feedback_text = f"<b>{feedback.volunteer.user.get_full_name()}:</b> {feedback.feedback}"
            elements.append(Paragraph(feedback_text, styles['BodyText']))
            elements.append(Spacer(1, 0.1*inch))
    else:
        elements.append(Paragraph("No feedback submitted.", styles['BodyText']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Evaluations
    elements.append(Paragraph("Volunteer Evaluations", heading_style))
    evaluations = event.evaluations.all()
    if evaluations:
        eval_data = [['Volunteer', 'Rating', 'Comments', 'Evaluated By']]
        for evaluation in evaluations:
            eval_data.append([
                evaluation.volunteer.user.get_full_name(),
                f"{evaluation.rating}/5",
                evaluation.comments[:50] + '...' if len(evaluation.comments) > 50 else evaluation.comments,
                evaluation.evaluated_by.get_full_name()
            ])
        eval_table = Table(eval_data, colWidths=[1.5*inch, 0.8*inch, 2.5*inch, 1.7*inch])
        eval_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        elements.append(eval_table)
    else:
        elements.append(Paragraph("No evaluations recorded.", styles['BodyText']))
    
    # Footer
    elements.append(Spacer(1, 0.5*inch))
    footer_text = f"<i>Report generated on {timezone.now().strftime('%B %d, %Y at %I:%M %p')}</i>"
    elements.append(Paragraph(footer_text, styles['Italic']))
    
    doc.build(elements)
    return response
