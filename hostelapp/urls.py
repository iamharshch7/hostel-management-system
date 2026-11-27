from django.urls import path
from . import views

urlpatterns = [

    # ================= HOME =================
    path("", views.home, name="home"),
    path("login-choice/", views.login_choice, name="login_choice"),

    # ================= AUTH =================
    path("admin-login/", views.admin_login, name="admin_login"),
    path("logout/", views.user_logout, name="logout"),

    # ================= STUDENT AUTH =================
    path("student/login/", views.student_login, name="student_login"),
    path("student/logout/", views.student_logout, name="student_logout"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),

    # ================= DASHBOARDS =================
    path("dashboard/admin/", views.admin_dashboard, name="admin_dashboard"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),

    # ================= STUDENT MANAGEMENT =================
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.add_student, name="add_student"),
    path("students/delete/<int:student_id>/", views.delete_student, name="delete_student"),
    path("students/deallocate/<int:student_id>/", views.deallocate_bed, name="deallocate_bed"),

    # ================= ROOM MANAGEMENT =================
    path("rooms/", views.room_management, name="room_management"),
    path("rooms/<int:room_id>/", views.room_detail, name="room_detail"),
    path("rooms/add/", views.add_room, name="add_room"),
    path("rooms/edit/<int:room_id>/", views.edit_room, name="edit_room"),
    path("rooms/delete/<int:room_id>/", views.delete_room, name="delete_room"),
    path("beds/add/<int:room_id>/", views.add_bed, name="add_bed"),
    

    # ================= FEE MANAGEMENT =================
    path("fees/", views.fee_management, name="fee_management"),
    path("fees/pay/<int:fee_id>/", views.pay_remaining_fee, name="pay_remaining_fee"),
    #path("fees/edit/<int:fee_id>/", views.edit_fee, name="edit_fee"),
    path("fees/delete/<int:fee_id>/", views.delete_fee, name="delete_fee"),
    path("fees/export/excel/", views.export_fee_excel, name="export_fee_excel"),

    # ================= NOTICE BOARD =================
    path("notices/", views.notice_management, name="notice_management"),
    path("notices/edit/<int:id>/", views.edit_notice, name="edit_notice"),
    path("notices/delete/<int:id>/", views.delete_notice, name="delete_notice"),
    path("student/notices/", views.student_notices, name="student_notices"),

    # ================= COMPLAINT MANAGEMENT =================
    path("complaints/add/", views.submit_complaint, name="add_complaint"),
    path("complaints/my/", views.my_complaints, name="my_complaints"),
    path("complaints/admin/", views.admin_complaints, name="admin_complaints"),
    path("complaints/update/<int:id>/", views.update_complaint, name="update_complaint"),
    path("complaints/delete/<int:id>/", views.delete_complaint, name="delete_complaint"),


    #==================student pages==================

    
    #================ student Login Section  ==================
    path("student/login/", views.student_login, name="student_login"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
   
    path("login/", views.login_choice, name="login"),

]