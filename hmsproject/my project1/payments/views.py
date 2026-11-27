"""Views for payments app."""
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from .models import Payment, PaymentSchedule
from django.urls import reverse_lazy


class PaymentCreateView(CreateView):
    """Create view for Payment."""
    model = Payment
    fields = ['booking', 'amount', 'payment_date', 'payment_method', 'payment_month', 'receipt_number', 'payment_for', 'remarks']
    template_name = 'payments/payment_form.html'
    success_url = reverse_lazy('payments:list')


class PaymentListView(ListView):
    """View for listing all payments."""
    model = Payment
    template_name = 'payments/payment_list.html'
    context_object_name = 'payments'
    paginate_by = 20
    


class PaymentDetailView(DetailView):
    """View for payment details."""
    model = Payment
    template_name = 'payments/payment_detail.html'
    context_object_name = 'payment'
    


class PendingPaymentsView(ListView):
    """View for listing pending payments."""
    model = Payment
    template_name = 'payments/pending_payments.html'
    context_object_name = 'payments'
    queryset = Payment.objects.filter(status='pending')
    


def payment_report(request):
    """View for payment report."""
    payments = Payment.objects.all()
    total_collected = sum(p.amount for p in payments if p.status == 'completed')
    total_pending = sum(p.amount for p in payments if p.status == 'pending')
    
    context = {
        'total_payments': payments.count(),
        'total_collected': total_collected,
        'total_pending': total_pending,
        'payments': payments,
    }
    return render(request, 'payments/payment_report.html', context)
