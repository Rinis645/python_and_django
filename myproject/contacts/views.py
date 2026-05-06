from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .forms import ContactForm
from .models import Contact

def home_view(request):
    total = Contact.objects.count()
    return render(request, 'contacts/home.html', {'total': total})

def add_contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_contacts')
    else:
        form = ContactForm()
    
    return render(request, 'contacts/contact_form.html', {'form': form})

def list_contacts_view(request):
    query = request.GET.get('q', '')
    if query:
        contacts = Contact.objects.filter(
            Q(first_name__icontains=query) | 
            Q(last_name__icontains=query) | 
            Q(email__icontains=query)
        )
    else:
        contacts = Contact.objects.all()
    
    return render(request, 'contacts/list_contacts.html', {'contacts': contacts})

def contact_detail_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return render(request, 'contacts/contact_detail.html', {'contact': contact})

def contact_update_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('contact_detail', pk=pk)
    else:
        form = ContactForm(instance=contact)
    
    return render(request, 'contacts/contact_form.html', {'form': form})

def contact_delete_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        return redirect('list_contacts')
    
    return render(request, 'contacts/contact_confirm_delete.html', {'contact': contact})
