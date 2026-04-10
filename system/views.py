from django.shortcuts import render, redirect, get_object_or_404
from .forms import VisitorForm
from .models import Visitor
from django.utils import timezone

# START → Arrives → Display Form
def register_visitor(request):
    if request.method == 'POST':
        form = VisitorForm(request.POST)
        
        # Valid Data?
        if form.is_valid():
            visitor = form.save()  # Save Data
            
            # Store in DB already done above
            
            # Notify Admin (optional)
            print("Admin notified for visitor:", visitor.name)
            
            return redirect('pending_visitors')
        else:
            return render(request, 'system/register.html', {
                'form': form,
                'error': 'Invalid data! Please correct the form.'
            })
    else:
        form = VisitorForm()
    
    return render(request, 'system/register.html', {'form': form})


# Admin Panel → Approve / Reject
def pending_visitors(request):
    visitors = Visitor.objects.filter(is_approved=False, is_rejected=False)
    return render(request, 'system/pending.html', {'visitors': visitors})


def approve_visitor(request, pk):
    visitor = get_object_or_404(Visitor, pk=pk)
    visitor.is_approved = True
    
    # Log Time In
    visitor.time_in = timezone.now()
    visitor.save()
    
    return redirect('pending_visitors')


def reject_visitor(request, pk):
    visitor = get_object_or_404(Visitor, pk=pk)
    visitor.is_rejected = True
    visitor.save()
    
    return redirect('pending_visitors')


# Visitor Leaves → Log Time Out
def visitor_exit(request, pk):
    visitor = get_object_or_404(Visitor, pk=pk)
    visitor.time_out = timezone.now()
    visitor.save()
    
    return redirect('report')


# Generate Report
def report(request):
    visitors = Visitor.objects.all()
    return render(request, 'system/report.html', {'visitors': visitors})
