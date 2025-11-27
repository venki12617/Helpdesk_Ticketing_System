from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('warden-dashboard/', views.warden_dashboard, name='warden_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),

    path('raise-ticket/', views.raise_ticket, name='raise_ticket'),
    path('my-tickets/', views.my_tickets, name='my_tickets'),
    path('delete-ticket/<int:ticket_id>/', views.delete_ticket, name='delete_ticket'),

    path('feedback/', views.feedback_view, name='feedback'),
    path('student-profile/', views.student_profile, name='student_profile'),
    path('admin-profile/', views.admin_profile, name='admin_profile'),
    path('warden-profile/', views.warden_profile, name='warden_profile'),

    # admin students (kept the old name)
    path('admin-students/', views.admin_students, name='admin_students'),

    # admin students CRUD — avoid using 'admin/' prefix
    path('admin-students/', views.admin_students, name='admin_students'),
    path('admin-students/add/', views.admin_add_student, name='admin_add_student'),
    path('admin-students/edit/<int:user_id>/', views.admin_edit_student, name='admin_edit_student'),
    path('admin-students/delete/<int:user_id>/', views.admin_delete_student, name='admin_delete_student'),
    path('admin-students/<int:user_id>/tickets/', views.admin_student_tickets, name='admin_student_tickets'),

    #path('admin-wardens/', views.admin_wardens, name='admin_wardens'),
     # Warden management (admin)
    path('admin-wardens/', views.admin_wardens, name='admin_wardens'),
    path('admin-wardens/add/', views.admin_add_warden, name='admin_add_warden'),
    path('admin-wardens/edit/<int:user_id>/', views.admin_edit_warden, name='admin_edit_warden'),
    path('admin-wardens/delete/<int:user_id>/', views.admin_delete_warden, name='admin_delete_warden'),

    path('admin-tickets/', views.admin_tickets, name='admin_tickets'),
    path('admin-feedback/', views.admin_feedback, name='admin_feedback'),

    path('warden-assigned-tickets/', views.warden_assigned_tickets, name='warden_assigned_tickets'),
    path('warden-pending-tickets/', views.warden_pending_tickets, name='warden_pending_tickets'),
    path('warden-resolved-tickets/', views.warden_resolved_tickets, name='warden_resolved_tickets'),

    # Warden update status
    path('warden-tickets/<int:ticket_id>/<str:new_status>/',views.warden_update_ticket_status,name='warden_update_ticket_status'),
    path('warden-feedback/', views.warden_feedback, name='warden_feedback'),


    # Admin Ticket Management
    path('admin-tickets/', views.admin_tickets, name='admin_tickets'),
    path('admin-tickets/assign/<int:ticket_id>/', views.admin_assign_ticket, name='admin_assign_ticket'),
    path('admin-tickets/status/<int:ticket_id>/<str:new_status>/', views.admin_update_ticket_status, name='admin_update_ticket_status'),
    path('admin-tickets/delete/<int:ticket_id>/', views.admin_delete_ticket, name='admin_delete_ticket'),


   
    # ... rest of your urls ...

]