
# Append PDF view to events/views.py
with open('events/views.py', 'a') as f:
    f.write("""

from .pdf_utils import generate_event_pdf_report

class EventPDFReportView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        event = get_object_or_404(Event, pk=self.kwargs['pk'])
        return self.request.user.is_priest() and event.ministry == self.request.user.assigned_ministry
    
    def get(self, request, pk):
        event = get_object_or_404(Event, pk=pk)
        return generate_event_pdf_report(event)
""")
print("View added successfully")
