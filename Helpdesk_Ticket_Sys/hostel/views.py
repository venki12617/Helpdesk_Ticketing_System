from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count

from .forms import SignUpForm, UserForm, ProfileForm
from .models import Profile, Ticket


def _is_admin_user(user):
    if user.is_superuser:
        return True
    try:
        return Profile.objects.get(user=user).role == 'admin'
    except Profile.DoesNotExist:
        return False


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            Profile.objects.create(
                user=user,
                phone=form.cleaned_data.get('phone', ''),
                role=form.cleaned_data.get('role', 'student')
            )
            messages.success(request, "Account created! Please log in.")
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'hostel/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            profile = Profile.objects.filter(user=user).first()
            if user.is_superuser or (profile and profile.role == 'admin'):
                return redirect('admin_dashboard')
            elif profile and profile.role == 'warden':
                return redirect('warden_dashboard')
            else:
                return redirect('student_dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'hostel/login.html')


def logout_view(request):
    auth_logout(request)
    return redirect('login')


@login_required
def admin_dashboard(request):
    total_students = Profile.objects.filter(role='student').count()
    total_wardens = Profile.objects.filter(role='warden').count()
    total_tickets = Ticket.objects.count()
    pending_tickets = Ticket.objects.filter(status='Pending').count()
    context = {
        'total_students': total_students,
        'total_wardens': total_wardens,
        'total_tickets': total_tickets,
        'pending_tickets': pending_tickets,
    }
    return render(request, 'hostel/admin_dashboard.html', context)


@login_required
def warden_dashboard(request):
    return render(request, 'hostel/warden_dashboard.html')


@login_required
def student_dashboard(request):
    return render(request, 'hostel/student_dashboard.html')


@login_required
def raise_ticket(request):
    if request.method == 'POST':
        student_name = request.POST.get('student_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        room_no = request.POST.get('room_no', '').strip()
        category = request.POST.get('category', 'Other')
        description = request.POST.get('description', '').strip()

        if not (student_name and phone and room_no and description):
            messages.error(request, "Please fill all required fields.")
            return render(request, 'hostel/raise_ticket.html', {'categories': [c[0] for c in Ticket.CATEGORY_CHOICES]})

        ticket = Ticket.objects.create(
            student_name=student_name,
            phone=phone,
            room_no=room_no,
            category=category,
            description=description,
            created_by=request.user
        )

        messages.success(request, f"Ticket #{ticket.id} created.")
        return redirect('my_tickets')

    return render(request, 'hostel/raise_ticket.html', {'categories': [c[0] for c in Ticket.CATEGORY_CHOICES]})


@login_required
def my_tickets(request):
    tickets_qs = Ticket.objects.filter(created_by=request.user).order_by('-created_at')
    context = {
        'tickets': tickets_qs,
        'tickets_count': tickets_qs.count(),
    }
    return render(request, 'hostel/my_tickets.html', context)


@login_required
def delete_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    if ticket.created_by != request.user and not request.user.is_superuser:
        messages.error(request, "You are not authorized to delete this ticket.")
        return redirect('my_tickets')

    if request.method == 'POST':
        ticket.delete()
        messages.success(request, f"Ticket #{ticket_id} deleted.")
        return redirect('my_tickets')

    return render(request, 'hostel/confirm_delete.html', {'ticket': ticket})


def feedback_view(request):
    return render(request, 'hostel/feedback.html')


def student_profile(request):
    return render(request, 'hostel/student_profile.html')


def admin_profile(request):
    return render(request, 'hostel/admin_profile.html')


def warden_profile(request):
    return render(request, 'hostel/warden_profile.html')



@login_required
def admin_students(request):
    """List students (annotated with ticket counts) — admin-only."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('student_dashboard')

    students = (Profile.objects.filter(role='student')
                .select_related('user')
                .annotate(ticket_count=Count('user__tickets'))
                .order_by('user__username'))

    return render(request, 'hostel/admin_students.html', {'students': students})


@login_required
def admin_add_student(request):
    """Show add-student form (GET) and create student (POST)."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_students')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        phone = request.POST.get('phone', '').strip()
        room_no = request.POST.get('room_no', '').strip()  # optional

        if not username or not password:
            messages.error(request, "Username and password are required.")
            return render(request, 'hostel/admin_student_form.html', {'mode': 'add', 'initial': request.POST})

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return render(request, 'hostel/admin_student_form.html', {'mode': 'add', 'initial': request.POST})

        # create user & profile
        user = User(username=username, email=email)
        user.set_password(password)
        user.save()

        profile = Profile.objects.create(user=user, phone=phone or '', role='student')
        # try to save room_no if Profile model has such a field
        if hasattr(profile, 'room_no'):
            setattr(profile, 'room_no', room_no)
            profile.save()

        messages.success(request, f"Student {user.username} created.")
        return redirect('admin_students')

    # GET -> show blank add form
    return render(request, 'hostel/admin_student_form.html', {'mode': 'add'})


@login_required
def admin_edit_student(request, user_id):
    """Edit an existing student's User and Profile (GET shows form, POST updates)."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('student_dashboard')

    user = get_object_or_404(User, id=user_id)
    profile, _ = Profile.objects.get_or_create(user=user, defaults={'phone':'', 'role':'student'})

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()  # optional, change only if provided
        phone = request.POST.get('phone', '').strip()
        room_no = request.POST.get('room_no', '').strip()

        if username:
            # ensure unique username (allow same if unchanged)
            if User.objects.filter(username=username).exclude(id=user.id).exists():
                messages.error(request, "Username already taken.")
                return redirect('admin_students')
            user.username = username

        user.email = email
        if password:
            user.set_password(password)
        user.save()

        profile.phone = phone
        # attempt to store room_no if Profile has such field
        if hasattr(profile, 'room_no'):
            setattr(profile, 'room_no', room_no)
        profile.save()

        messages.success(request, f"Student {user.username} updated.")
        return redirect('admin_students')

    # GET -> render form populated with current values
    initial = {
        'username': user.username,
        'email': user.email,
        'phone': getattr(profile, 'phone', ''),
        'room_no': getattr(profile, 'room_no', ''),
    }
    return render(request, 'hostel/admin_student_form.html', {'mode': 'edit', 'initial': initial, 'editing_user': user})


@login_required
def admin_delete_student(request, user_id):
    """Show confirmation (GET) and delete (POST)."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_students')

    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f"Student {username} deleted.")
        return redirect('admin_students')

    # GET -> confirmation page
    return render(request, 'hostel/admin_confirm_delete.html', {'object': user, 'obj_type': 'student'})

@login_required
def admin_student_tickets(request, user_id):
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_dashboard')

    student_user = get_object_or_404(User, id=user_id)
    tickets = Ticket.objects.filter(created_by=student_user).order_by('-created_at')
    return render(request, 'hostel/admin_student_tickets.html', {
        'student_user': student_user,
        'tickets': tickets,
    })


#@login_required
#def admin_wardens(request):
#    return render(request, 'hostel/admin_wardens.html')

# ---------------------------
# ADMIN – WARDENS CRUD
# ---------------------------

@login_required
def admin_wardens(request):
    """List all wardens (admin only)."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('student_dashboard')

    wardens = (
        Profile.objects
        .filter(role='warden')
        .select_related('user')
        .order_by('user__username')
    )

    context = {'wardens': wardens}
    return render(request, 'hostel/admin_wardens.html', context)


@login_required
def admin_add_warden(request):
    """Create a new warden (User + Profile)."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_wardens')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        phone = request.POST.get('phone', '').strip()
        assigned_block = request.POST.get('assigned_block', '').strip()

        if not username or not password:
            messages.error(request, "Username and password are required.")
            initial = request.POST
            return render(request, 'hostel/admin_warden_form.html', {
                'mode': 'add',
                'initial': initial,
            })

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            initial = request.POST
            return render(request, 'hostel/admin_warden_form.html', {
                'mode': 'add',
                'initial': initial,
            })

        # create user
        user = User(username=username, email=email)
        user.set_password(password)
        user.save()

        # create profile as warden
        Profile.objects.create(
            user=user,
            phone=phone or '',
            role='warden',
            room_no=assigned_block or ''
        )

        messages.success(request, f"Warden {user.username} created.")
        return redirect('admin_wardens')

    # GET -> blank form
    return render(request, 'hostel/admin_warden_form.html', {
        'mode': 'add',
        'initial': {},
    })


@login_required
def admin_edit_warden(request, user_id):
    """Edit an existing warden."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_wardens')

    user = get_object_or_404(User, id=user_id)
    profile, _ = Profile.objects.get_or_create(
        user=user,
        defaults={'phone': '', 'role': 'warden'}
    )

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        phone = request.POST.get('phone', '').strip()
        assigned_block = request.POST.get('assigned_block', '').strip()

        if username:
            if User.objects.filter(username=username).exclude(id=user.id).exists():
                messages.error(request, "Username already taken.")
                return redirect('admin_wardens')
            user.username = username

        user.email = email
        if password:
            user.set_password(password)
        user.save()

        profile.phone = phone
        profile.role = 'warden'
        profile.room_no = assigned_block
        profile.save()

        messages.success(request, f"Warden {user.username} updated.")
        return redirect('admin_wardens')

    # GET – prefill form
    initial = {
        'username': user.username,
        'email': user.email,
        'phone': profile.phone,
        'assigned_block': profile.room_no,
    }
    return render(request, 'hostel/admin_warden_form.html', {
        'mode': 'edit',
        'initial': initial,
        'editing_user': user,
    })


@login_required
def admin_delete_warden(request, user_id):
    """Confirm + delete a warden."""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_wardens')

    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f"Warden {username} deleted.")
        return redirect('admin_wardens')

    return render(request, 'hostel/admin_confirm_delete_warden.html', {
        'warden_user': user
    })    


#@login_required
#def admin_tickets(request):
 #   return render(request, 'hostel/admin_tickets.html')


@login_required
def admin_feedback(request):
    return render(request, 'hostel/admin_feedback.html')


# ---------------------------
# WARDEN: Ticket views
# ---------------------------
@login_required
def warden_assigned_tickets(request):
    """All tickets assigned to this warden"""
    tickets = (
        Ticket.objects
        .filter(assigned_to=request.user)
        .order_by('-created_at')
    )
    return render(request, 'hostel/warden_assigned_tickets.html', {
        'tickets': tickets,
    })


@login_required
def warden_pending_tickets(request):
    """Only Pending / In Progress tickets for this warden"""
    tickets = (
        Ticket.objects
        .filter(
            assigned_to=request.user,
            status__in=['Pending', 'In Progress']
        )
        .order_by('-created_at')
    )
    return render(request, 'hostel/warden_pending_tickets.html', {
        'tickets': tickets,
    })


@login_required
def warden_resolved_tickets(request):
    """Only Resolved tickets for this warden"""
    tickets = (
        Ticket.objects
        .filter(
            assigned_to=request.user,
            status='Resolved'
        )
        .order_by('-created_at')
    )
    return render(request, 'hostel/warden_resolved_tickets.html', {
        'tickets': tickets,
    })


@login_required
def warden_update_ticket_status(request, ticket_id, new_status):
    """
    Warden can change status of tickets assigned to them.
    Allowed: Pending, In Progress, Resolved, Cancelled
    """
    # only wardens, and only for their own tickets
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        messages.error(request, "Unauthorized")
        return redirect('warden_dashboard')

    if profile.role != 'warden':
        messages.error(request, "Unauthorized")
        return redirect('warden_dashboard')

    ticket = get_object_or_404(Ticket, id=ticket_id, assigned_to=request.user)

    allowed_status = ['Pending', 'In Progress', 'Resolved', 'Cancelled']
    if new_status not in allowed_status:
        messages.error(request, "Invalid status")
        return redirect('warden_assigned_tickets')

    ticket.status = new_status
    ticket.save()
    messages.success(request, f"Ticket #{ticket.id} status updated to {new_status}.")

    # After update, send them back to Assigned list
    return redirect('warden_assigned_tickets')
    

@login_required
def warden_feedback(request):
    return render(request, 'hostel/warden_feedback.html')


# ---------------------------
# ADMIN: Manage Tickets
# ---------------------------
@login_required
def admin_tickets(request):
    """Display all tickets for admin to manage"""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('student_dashboard')

    tickets = Ticket.objects.select_related('created_by', 'assigned_to').order_by('-created_at')
    wardens = Profile.objects.filter(role='warden').select_related('user')

    return render(request, 'hostel/admin_tickets.html', {
        'tickets': tickets,
        'wardens': wardens
    })


@login_required
def admin_assign_ticket(request, ticket_id):
    """Assign a warden to a ticket"""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_tickets')

    ticket = get_object_or_404(Ticket, id=ticket_id)
    wardens = Profile.objects.filter(role='warden').select_related('user')

    if request.method == 'POST':
        warden_id = request.POST.get('warden')
        if not warden_id:
            messages.error(request, "Please select a warden")
            return redirect('admin_assign_ticket', ticket_id=ticket.id)

        warden = get_object_or_404(User, id=warden_id)
        ticket.assigned_to = warden
        ticket.status = "In Progress"
        ticket.save()

        messages.success(request, f"Ticket #{ticket.id} assigned to {warden.username}")
        return redirect('admin_tickets')

    return render(request, 'hostel/assign_ticket.html', {
        'ticket': ticket,
        'wardens': wardens
    })


@login_required
def admin_update_ticket_status(request, ticket_id, new_status):
    """Update ticket status"""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_tickets')

    ticket = get_object_or_404(Ticket, id=ticket_id)

    if new_status not in ['Pending', 'In Progress', 'Resolved', 'Cancelled']:
        messages.error(request, "Invalid status")
        return redirect('admin_tickets')

    ticket.status = new_status
    ticket.save()
    messages.success(request, f"Ticket #{ticket.id} updated to {new_status}")
    return redirect('admin_tickets')


@login_required
def admin_delete_ticket(request, ticket_id):
    """Delete ticket from admin side"""
    if not _is_admin_user(request.user):
        messages.error(request, "Unauthorized")
        return redirect('admin_tickets')

    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        ticket.delete()
        messages.success(request, f"Ticket #{ticket_id} deleted successfully")
        return redirect('admin_tickets')

    return render(request, 'hostel/admin_confirm_delete_ticket.html', {'ticket': ticket})    