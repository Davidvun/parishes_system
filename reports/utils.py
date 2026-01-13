from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from io import BytesIO
from django.utils import timezone

def generate_event_pdf(event):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []
    
    styles = getSampleStyleSheet()
    title_style = styles['Heading1']
    normal_style = styles['Normal']
    
    # Title
    elements.append(Paragraph(f"Event Report: {event.title}", title_style))
    elements.append(Spacer(1, 12))
    
    # Event Details
    elements.append(Paragraph(f"<b>Date:</b> {event.start_datetime.strftime('%B %d, %Y at %I:%M %p')}", normal_style))
    elements.append(Paragraph(f"<b>Location:</b> {event.location}", normal_style))
    elements.append(Paragraph(f"<b>Ministry:</b> {event.ministry.name}", normal_style))
    elements.append(Spacer(1, 12))
    
    # Description
    elements.append(Paragraph("<b>Description:</b>", styles['Heading3']))
    elements.append(Paragraph(event.description, normal_style))
    elements.append(Spacer(1, 12))
    
    # Statistics
    volunteers = event.assigned_volunteers.all()
    attendance_count = event.attendance_records.count()
    
    elements.append(Paragraph("<b>Statistics:</b>", styles['Heading3']))
    elements.append(Paragraph(f"Total Volunteers Assigned: {volunteers.count()}", normal_style))
    elements.append(Paragraph(f"Total Attendance Logged: {attendance_count}", normal_style))
    elements.append(Spacer(1, 20))
    
    # Volunteer List
    elements.append(Paragraph("<b>Assigned Volunteers:</b>", styles['Heading2']))
    elements.append(Spacer(1, 12))
    
    if volunteers.exists():
        data = [['Name', 'Role', 'Status']]
        for volunteer in volunteers:
            data.append([
                volunteer.user.get_full_name(),
                volunteer.user.get_role_display(),
                'Active' if volunteer.is_active else 'Inactive'
            ])
            
        table = Table(data, colWidths=[200, 150, 100])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        elements.append(table)
    else:
        elements.append(Paragraph("No volunteers assigned to this event.", normal_style))
        
    doc.build(elements)
    buffer.seek(0)
    return buffer
