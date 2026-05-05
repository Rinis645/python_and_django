from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.middleware.csrf import get_token
from .forms import ContactForm
from .models import Contact

def get_nav():
    return """
        <nav>
            <a href="/">Home</a> | 
            <a href="/add-contact/">Add Contact</a> | 
            <a href="/list/">List Contacts</a>
        </nav>
        <hr>
    """

def home_view(request):
    return HttpResponse(f"""
        <h1>Home Tab</h1>
        {get_nav()}
        <p>This is the main dashboard. Statistics will be displayed here in the future.</p>
    """)

def add_contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/list/')
    else:
        form = ContactForm()
    
    form_html = "".join([f"<p>{field.label}: {field}</p>" for field in form])
    
    return HttpResponse(f"""
        <h1>Add Contact Tab</h1>
        {get_nav()}
        <form method="post">
            <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
            {form_html}
            <button type="submit">Save Contact</button>
        </form>
    """)

def list_contacts_view(request):
    contacts = Contact.objects.all()
    
    if not contacts:
        contacts_html = "<p>No contacts found. <a href='/add-contact/'>Add one now!</a></p>"
    else:
        contacts_html = "<ul>"
        for c in contacts:
            contacts_html += f"<li>{c.first_name} {c.last_name} <a href='/contact/{c.id}/'><button>Show</button></a></li>"
        contacts_html += "</ul>"
    
    return HttpResponse(f"""
        <h1>Contact List Tab</h1>
        {get_nav()}
        {contacts_html}
    """)

def contact_detail_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return HttpResponse(f"""
        <h1>Contact Details</h1>
        {get_nav()}
        <p><strong>First Name:</strong> {contact.first_name}</p>
        <p><strong>Last Name:</strong> {contact.last_name}</p>
        <p><strong>Email:</strong> {contact.email}</p>
        <p><strong>Phone:</strong> {contact.phone_number or 'N/A'}</p>
        <p><strong>Address:</strong> {contact.address or 'N/A'}</p>
        <hr>
        <a href="/contact/{contact.id}/edit/"><button>Edit</button></a>
        <a href="/contact/{contact.id}/delete/"><button style="color:red;">Delete</button></a>
        <br><br>
        <a href="/list/">Back to List</a>
    """)

def contact_update_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect(f'/contact/{contact.id}/')
    else:
        form = ContactForm(instance=contact)
    
    form_html = "".join([f"<p>{field.label}: {field}</p>" for field in form])
    
    return HttpResponse(f"""
        <h1>Edit Contact</h1>
        {get_nav()}
        <form method="post">
            <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
            {form_html}
            <button type="submit">Update Contact</button>
        </form>
        <br>
        <a href="/contact/{contact.id}/">Cancel</a>
    """)

def contact_delete_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        return redirect('/list/')
    
    return HttpResponse(f"""
        <h1>Delete Contact</h1>
        {get_nav()}
        <p>Are you sure you want to delete <strong>{contact.first_name} {contact.last_name}</strong>?</p>
        <form method="post">
            <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
            <button type="submit" style="color:red;">Yes, Delete</button>
        </form>
        <br>
        <a href="/contact/{contact.id}/">No, Cancel</a>
    """)
