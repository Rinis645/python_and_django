from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.middleware.csrf import get_token
from django.db.models import Q
from .forms import ContactForm
from .models import Contact

def get_style():
    return """
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; color: #333; margin: 0; padding: 20px; }
        .container { max-width: 800px; margin: auto; background: white; padding: 30px; border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
        nav { background: #2c3e50; padding: 15px; border-radius: 8px; margin-bottom: 25px; display: flex; gap: 20px; }
        nav a { color: white; text-decoration: none; font-weight: bold; transition: color 0.3s; }
        nav a:hover { color: #3498db; }
        .btn { background: #3498db; color: white; border: none; padding: 8px 15px; border-radius: 5px; cursor: pointer; text-decoration: none; font-size: 14px; }
        .btn:hover { background: #2980b9; }
        .btn-delete { background: #e74c3c; }
        .btn-delete:hover { background: #c0392b; }
        input[type="text"], input[type="email"], textarea, select { width: 100%; padding: 12px; margin: 10px 0; border: 1px solid #ddd; border-radius: 6px; box-sizing: border-box; }
        ul { list-style: none; padding: 0; }
        li { background: #fff; margin-bottom: 10px; padding: 15px; border-radius: 8px; border-left: 5px solid #3498db; display: flex; justify-content: space-between; align-items: center; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
        .search-box { display: flex; gap: 10px; margin-bottom: 20px; }
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-top: 20px; }
        .stat-card { background: #ecf0f1; padding: 20px; border-radius: 8px; text-align: center; }
        .stat-card h3 { margin: 0; color: #7f8c8d; font-size: 14px; }
        .stat-card p { margin: 10px 0 0; font-size: 24px; font-weight: bold; color: #2c3e50; }
        .error-msg { color: #e74c3c; font-size: 13px; margin-bottom: 10px; display: block; background: #fee2e2; padding: 10px; border-radius: 5px; }
    </style>
    """

def get_nav():
    return """
    <nav>
        <a href="/">Dashboard</a>
        <a href="/add-contact/">+ New Contact</a>
        <a href="/list/">Directory</a>
    </nav>
    """

def home_view(request):
    total = Contact.objects.count()
    return HttpResponse(f"""
        {get_style()}
        <div class="container">
            <h1>Dashboard</h1>
            {get_nav()}
            <div class="stats-grid">
                <div class="stat-card">
                    <h3>Total Contacts</h3>
                    <p>{total}</p>
                </div>
                <div class="stat-card">
                    <h3>Recent Growth</h3>
                    <p>+ {total}</p>
                </div>
            </div>
            <p style="margin-top:30px;">Welcome to your Contact Management System. Use the tabs above to navigate.</p>
        </div>
    """)

def add_contact_view(request):
    errors = ""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/list/')
        else:
            for field, field_errors in form.errors.items():
                label = field.replace('_', ' ').title() if field != '__all__' else "Error"
                for error in field_errors:
                    errors += f"<span class='error-msg'><strong>{label}:</strong> {error}</span>"
    else:
        form = ContactForm()
    
    form_html = "".join([f"<label>{field.label}</label>{field}" for field in form])
    
    return HttpResponse(f"""
        {get_style()}
        <div class="container">
            <h1>Add New Contact</h1>
            {get_nav()}
            {errors}
            <form method="post">
                <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
                {form_html}
                <button type="submit" class="btn">Create Contact</button>
            </form>
        </div>
    """)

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
    
    contacts_html = ""
    for c in contacts:
        contacts_html += f"""
            <li>
                <div>
                    <strong>{c.first_name} {c.last_name}</strong><br>
                    <small style="color:#7f8c8d;">{c.email}</small>
                </div>
                <a href="/contact/{c.id}/" class="btn">View Profile</a>
            </li>
        """
    
    if not contacts:
        contacts_html = "<p>No matches found.</p>"

    return HttpResponse(f"""
        {get_style()}
        <div class="container">
            <h1>Contact Directory</h1>
            {get_nav()}
            <form method="get" class="search-box">
                <input type="text" name="q" placeholder="Search by name or email..." value="{query}">
                <button type="submit" class="btn">Search</button>
                {f'<a href="/list/" class="btn" style="background:#95a5a6;">Clear</a>' if query else ''}
            </form>
            <ul>{contacts_html}</ul>
        </div>
    """)

def contact_detail_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    return HttpResponse(f"""
        {get_style()}
        <div class="container">
            <h1>Contact Details</h1>
            {get_nav()}
            <div style="background:#f9f9f9; padding:20px; border-radius:8px;">
                <p><strong>First Name:</strong> {contact.first_name}</p>
                <p><strong>Last Name:</strong> {contact.last_name}</p>
                <p><strong>Email:</strong> {contact.email}</p>
                <p><strong>Phone:</strong> {contact.phone_number or 'N/A'}</p>
                <p><strong>Address:</strong> {contact.address or 'N/A'}</p>
            </div>
            <div style="margin-top:20px; display:flex; gap:10px;">
                <a href="/contact/{contact.id}/edit/" class="btn">Edit Information</a>
                <a href="/contact/{contact.id}/delete/" class="btn btn-delete">Delete Contact</a>
            </div>
            <br>
            <a href="/list/" style="color:#3498db; text-decoration:none;">&larr; Back to Directory</a>
        </div>
    """)

def contact_update_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    errors = ""
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect(f'/contact/{contact.id}/')
        else:
            for field, field_errors in form.errors.items():
                label = field.replace('_', ' ').title() if field != '__all__' else "Error"
                for error in field_errors:
                    errors += f"<span class='error-msg'><strong>{label}:</strong> {error}</span>"
    else:
        form = ContactForm(instance=contact)
    
    form_html = "".join([f"<label>{field.label}</label>{field}" for field in form])
    
    return HttpResponse(f"""
        {get_style()}
        <div class="container">
            <h1>Edit Contact</h1>
            {get_nav()}
            {errors}
            <form method="post">
                <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
                {form_html}
                <button type="submit" class="btn">Save Changes</button>
            </form>
            <br>
            <a href="/contact/{contact.id}/" style="color:#7f8c8d;">Cancel</a>
        </div>
    """)

def contact_delete_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        contact.delete()
        return redirect('/list/')
    
    return HttpResponse(f"""
        {get_style()}
        <div class="container">
            <h1>Delete Confirmation</h1>
            {get_nav()}
            <div style="background:#fff5f5; border:1px solid #feb2b2; color:#c53030; padding:20px; border-radius:8px;">
                <p>Are you sure you want to permanently delete <strong>{contact.first_name} {contact.last_name}</strong>?</p>
                <form method="post">
                    <input type="hidden" name="csrfmiddlewaretoken" value="{get_token(request)}">
                    <button type="submit" class="btn btn-delete">Confirm Permanent Delete</button>
                </form>
            </div>
            <br>
            <a href="/contact/{contact.id}/" style="color:#7f8c8d;">No, take me back</a>
        </div>
    """)
