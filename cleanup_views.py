# Clean up views.py and add proper PDF view
with open('events/views.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find where the bad code starts (around line 328)
clean_lines = lines[:328]

# Add the proper view
clean_lines.append('\n\nfrom .pdf_utils import generate_event_pdf_report\n\n')
clean_lines.append('class EventPDFReportView(LoginRequiredMixin, UserPassesTestMixin, View):\n')
clean_lines.append('    def test_func(self):\n')
clean_lines.append('        event = get_object_or_404(Event, pk=self.kwargs[\'pk\'])\n')
clean_lines.append('        return self.request.user.is_priest() and event.ministry == self.request.user.assigned_ministry\n')
clean_lines.append('    \n')
clean_lines.append('    def get(self, request, pk):\n')
clean_lines.append('        event = get_object_or_404(Event, pk=pk)\n')
clean_lines.append('        return generate_event_pdf_report(event)\n')

with open('events/views.py', 'w', encoding='utf-8') as f:
    f.writelines(clean_lines)

print("Views file cleaned and PDF view added successfully")
