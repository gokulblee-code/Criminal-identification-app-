import re

import django
from django.shortcuts import render, redirect,get_object_or_404
from .forms import *
from .models import *
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q
import calendar
from datetime import date
from django.shortcuts import render
from .models import Staff, Attendance


def userhome(request):
    return render(request, 'userhome.html')

def landingheader1(request):
    return render(request, 'landingheader1.html')

def landing(request):
    return render(request, 'landing.html')

def stationhome(request):
    return render(request, 'stationhome.html')

def staffhome(request):
    return render(request, 'staffhome.html')

def Userhome(request):
    return render(request, 'Userhome.html')  

def adminhome(request):
    return render(request, 'adminhome.html')

def userheader(request):
    return render(request, 'userheader.html')

def adminheader(request):
    return render(request, 'adminheader.html')

def staffheader(request):
    return render(request, 'staffheader.html')

def stationheader(request):
    return render(request, 'stationheader.html')

def userregister(request):
     if request.method == 'POST':
          user_form = UserForm(request.POST)
          login_form = LoginForm(request.POST)
          if user_form.is_valid() and login_form.is_valid():
    
               login_instance=login_form.save(commit=False)
               login_instance.usertype = 'user'
               login_instance.save()
               user=user_form.save(commit=False)
               user.loginid=login_instance
               user.save()
               return redirect('landing')
     else:
          user_form = UserForm()
          login_form = LoginForm()
     return render(request, 'userregistration.html', {'user_form': user_form, 'login_form': login_form})

def staffregister(request):
     station_id = request.session.get('station_id')
     station = Stationregistration.objects.get(loginid__id=station_id)
     if request.method == 'POST':
          staff_form = Stafform(request.POST)
          login_form = LoginForm(request.POST)
          if staff_form.is_valid() and login_form.is_valid():
    
               login_instance=login_form.save(commit=False)
               login_instance.usertype = 'staff'
               login_instance.save()
               staff=staff_form.save(commit=False)
               staff.loginid=login_instance
               staff.station_id=station
               staff.save()
               return redirect('stationhome')
     else:
          staff_form = Stafform()
          login_form = LoginForm()
     return render(request, 'staffregistration.html', {'staff_form': staff_form, 'login_form': login_form})

def stationregister(request):
     if request.method == 'POST':
          station_form = StationregistrationForm(request.POST)
          login_form = LoginForm(request.POST)
          if station_form.is_valid() and login_form.is_valid():
    
               login_instance=login_form.save(commit=False)
               login_instance.usertype = 'station'
               login_instance.save()
               station=station_form.save(commit=False)
               station.loginid=login_instance
               station.save()
               return redirect('landing')
     else:
          station_form = StationregistrationForm()
          login_form = LoginForm()
     return render(request, 'stationregistration.html', {'station_form': station_form, 'login_form': login_form})

def admindashboard(request):
    return render(request, 'admindashboard.html')

def admin_userview(request):
    A = User.objects.all()
    return render(request, 'admin_userview.html', {'users': A})

def admin_staffview(request):
    B = Staff.objects.all()
    return render(request, 'admin_staffview.html', {'staff_members': B})    

def admin_stationview(request):
    C = Stationregistration.objects.all()
    return render(request, 'admin_stationview.html', {'stations': C})

def approve_station(request, station_id):
    station = Stationregistration.objects.get(id=station_id)
    station.loginid.status = 1  # Approved
    station.loginid.save()
    return redirect('admin_stationview')

def reject_station(request, station_id):
    station = Stationregistration.objects.get(id=station_id)
    station.loginid.status = 2  # Rejected
    station.loginid.save()
    return redirect('admin_stationview')

def approve_staff(request, staff_id):   
    staff = Staff.objects.get(id=staff_id)
    staff.loginid.status = 1  # Approved
    staff.loginid.save()
    return redirect('admin_staffview')  

def reject_staff(request, staff_id):   
    staff = Staff.objects.get(id=staff_id)
    staff.loginid.status = 2  # Rejected
    staff.loginid.save()
    return redirect('admin_staffview')  



def loginform(request):
    if request.method == 'POST':
        form = CustomLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            try:
                login_instance = Login.objects.get(email=email, password=password)
                if login_instance.usertype == 'admin':
                    return redirect('adminhome')
                elif login_instance.usertype == 'user':
                    request.session['user_id'] = login_instance.id
                    return redirect('userhome')
                elif login_instance.usertype == 'staff':
                    if login_instance.status == 1:
                        request.session['staff_id'] = login_instance.id
                        return redirect('staffhome')
                    else:
                        messages.error(request, 'Your staff account is not approved yet.')
                        return redirect('loginform')
                elif login_instance.usertype == 'station':
                    request.session['station_id'] = login_instance.id
                    if login_instance.status == 1:
                        return redirect('stationhome')
                    else:
                        messages.error(request, 'Your station account is not approved yet.')
                        return redirect('loginform')
            except Login.DoesNotExist:
                messages.error(request, 'Invalid email or password.')
                return redirect('loginform')
    else:
        form = CustomLoginForm()
    return render(request, 'loginform.html', {'form': form})

def admin_userview(request):
    users = User.objects.all()
    return render(request, 'admin_userview.html', {'users': users})

def admin_staffview(request):
    staff_members = Staff.objects.all()
    return render(request, 'admin_staffview.html', {'staff_members': staff_members})

def admin_stationview(request):
    stations = Stationregistration.objects.all()
    return render(request, 'admin_stationview.html', {'stations': stations})

def admindashboard(request):
    return render(request, 'admindashboard.html')   

def staffdashboard(request):
    return render(request, 'staffdashboard.html')


def logout(request):
    request.session.flush()
    return redirect('landing')


def staffprofile(request):
    staff_id = request.session.get('staff_id')
    user = get_object_or_404(Staff, loginid__id=staff_id)

    if request.method == 'POST':
        staff_form = Stafform(request.POST, instance=user)
        if staff_form.is_valid():
            staff_form.save()
            return redirect('staffhome')
    else:
        staff_form = Stafform(instance=user)

    return render(request, 'staffprofile.html', {'staff_form': staff_form})
    
def stationprofile(request):
    station_id = request.session.get('station_id')
    user = get_object_or_404(Stationregistration, loginid__id=station_id)

    if request.method == 'POST':
        station_form = StationregistrationForm(request.POST, instance=user)
        if station_form.is_valid():
            station_form.save()
            return redirect('stationhome')
    else:
        station_form = StationregistrationForm(instance=user)

    return render(request, 'stationprofile.html', {'station_form': station_form})
    
def userprofile(request):
    user_id = request.session.get('user_id')
    user = get_object_or_404(User, loginid__id=user_id)

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=user)
        if user_form.is_valid():
            user_form.save()
            return redirect('userhome')
    else:
        user_form = UserForm(instance=user)

    return render(request, 'userprofile.html', {'user_form': user_form})
      
def user_stationview(request):
    query = request.GET.get('q')

    if query:
        users = Stationregistration.objects.filter(
            Q(pincode=query) |
            Q(contactno__icontains=query)
        )
    else:
        users = Stationregistration.objects.all()
    return render(request, 'user_stationview.html', {'users': users})  
  

def caseregistration(request, id):
    station = Stationregistration.objects.get(id=id)
    if request.method == 'POST':
        case_form = CaseregistrationForm(request.POST)
        if case_form.is_valid():
            case_instance = case_form.save(commit=False)
            case_instance.loginid = User.objects.get(loginid__id=request.session.get('user_id'))
            case_instance.stationid = station
            case_instance.save()
            return redirect('userhome')
        else:
            print('caseregistration errors:', case_form.errors)
    else:
        case_form = CaseregistrationForm()
    return render(request, 'caseregistration.html', {'case_form': case_form, 'station': station})

def usercaseview(request):
    user_id = request.session.get('user_id')
    user = User.objects.get(loginid=user_id)

    cases = Caseregistration.objects.filter(loginid=user)
    # print("CASES:", cases)

    return render(request, 'usercaseview.html', {'cases': cases})



def user_case_view_edit(request, id):
    data = Caseregistration.objects.get(id=id)

    if request.method == 'POST':
        form1 = CaseregistrationForm(request.POST, request.FILES, instance=data)
        if form1.is_valid():
            form1.save()
            return redirect('usercaseview')
    else:
        form1 = CaseregistrationForm(instance=data)

    return render(request, 'user_case_edit.html', {'form1': form1})
    

def user_case_view_delete(request, id):
    data = Caseregistration.objects.get(id=id)
    data.delete()
    return redirect('usercaseview')

def stationcaseview(request):
    station_id = request.session.get('station_id')
    station = Stationregistration.objects.get(loginid__id=station_id)

    cases = Caseregistration.objects.filter(stationid=station)
    # print("CASES:", cases)

    return render(request, 'stationcaseview.html', {'cases': cases})

def fir(request, id):

    # get selected case
    case = get_object_or_404(Caseregistration, id=id)

    # get station from session
    station_id = request.session.get('station_id')
    station = get_object_or_404(Stationregistration, loginid__id=station_id)

    if request.method == 'POST':
        form = firForm(request.POST)

        if form.is_valid():
            fir_instance = form.save(commit=False)

            # assign station and case
            fir_instance.stationid = station
            fir_instance.caseid = case

            fir_instance.save()

            return redirect('stationcaseview')

        else:
            print(form.errors)

    else:
        form = firForm()

    return render(request, 'fir.html', {
        'form': form,
        'case': case,
        'station': station
    })


def casestatus(request, id):

    case = get_object_or_404(Caseregistration, id=id)
    stationid=request.session.get('station_id')
    station = Stationregistration.objects.get(loginid__id=stationid)
    if request.method == 'POST':
        form = casestatusForm(request.POST)
        if form.is_valid():
            case_instance = form.save(commit=False)
            case_instance.caseid = case
            case_instance.station_id = station
            case_instance.save()
            return redirect('stationcaseview')
        else:
            print(form.errors)
    else:
        form = casestatusForm()
    return render(request, 'Casestatus.html', {
        'case_status_form': form,
        'case': case,
       
    })
def stationcasestatusview(request):

    station_id = request.session.get('station_id')
    station = Stationregistration.objects.get(loginid__id=station_id)

    cases = Case_status.objects.filter(station_id=station)

    return render(request, 'stationcasestatusview.html', {'cases': cases})

def stationcasestatusviewedit(request,id):
    data = Case_status.objects.get(id=id)

    if request.method == 'POST':
        form1 = casestatusForm(request.POST,instance=data)
        if form1.is_valid():
            form1.save()
            return redirect('stationcasestatusview')
    else:
        form1 = casestatusForm(instance=data)
    return render(request, 'stationcasestatusviewedit.html', {'form1': form1})

def stationcasestatusviewdelete(request, id):

    data = Case_status.objects.get(id=id)
    data.delete()
    return redirect('stationcasestatusview')

def usercasestatusview(request, id):

    case = get_object_or_404(Caseregistration, id=id)
    case_status = Case_status.objects.filter(caseid=case)
    return render(request, 'usercasestatusview.html', {'case_status': case_status})

def criminallist(request):
    staff_id=request.session.get('staff_id')
    staff = Staff.objects.get(loginid__id=staff_id)
    if request.method == 'POST':
        criminal_form = CriminallistForm(request.POST,request.FILES)
        if criminal_form.is_valid():
            criminal_instance = criminal_form.save(commit=False)

            criminal_instance.Staff_ID = staff
            criminal_instance.save()
            return redirect('staffhome')
        else:
            print('criminallist errors:', criminal_form.errors)
    else:
        criminal_form = CriminallistForm()
    return render(request, 'criminallist.html', {'criminal_form': criminal_form, 'staff': staff})
     
def criminallistview(request):
    staff_id=request.session.get('staff_id')
    staff = Staff.objects.get(loginid__id=staff_id)
    cases = Criminallist.objects.filter(Staff_ID=staff)
    return render(request, 'criminallistview.html', {'cases': cases})

def criminallistviewedit(request,id):
    data = Criminallist.objects.get(id=id)

    if request.method == 'POST':
        form1 = CriminallistForm(request.POST,request.FILES,instance=data)
        if form1.is_valid():
            form1.save()
            return redirect('criminallistview')
    else:
        form1 = CriminallistForm(instance=data)
    return render(request, 'criminallistviewedit.html', {'form1': form1})

def criminallistviewdelete(request, id):

    data = Criminallist.objects.get(id=id)
    data.delete()
    return redirect('criminallistview') 

def view_criminallist(request):
    cases = Criminallist.objects.all()
    return render(request, 'view_criminallist.html', {'cases': cases})


def stafflist(request):
    station=Stationregistration.objects.get(loginid__id=request.session.get('station_id'))
    cases = Staff.objects.filter(station_id=station)    
    return render(request, 'stafflist.html', {'cases': cases})

def absent_staff(request, staff_id):   
    staff = Staff.objects.get(id=staff_id)
    Attendance.objects.create(staff_id=staff, attendance_status='Absent')
    return redirect('stafflist')

def present_staff(request, staff_id):   
    staff = Staff.objects.get(id=staff_id)
    Attendance.objects.create(staff_id=staff, attendance_status='Present')
    return redirect('stafflist') 
 
def staff_attendance_view(request):
    staff_id = request.session.get('staff_id')
    staff = Staff.objects.get(loginid__id=staff_id)

    users = Attendance.objects.filter(staff_id=staff)

    salary = Salary.objects.filter(designation__iexact=staff.designation).first()

    return render(request, 'staff_attendance_view.html',
                  {'users': users, 'salary': salary})

def salary(request):
    if request.method == 'POST':
        salary_form = SalaryForm(request.POST)
        if salary_form.is_valid():
            salary_instance = salary_form.save(commit=False)
            total_salary = (float(salary_instance.basic_salary) + float(salary_instance.hra) + float(salary_instance.da)) - float(salary_instance.pf)
            salary_instance.total_salary = total_salary

            salary_instance.save()
            return redirect('adminhome')
        else:
            print('salary errors:', salary_form.errors)
    else:
        salary_form = SalaryForm()
    return render(request, 'salary.html', {'salary_form': salary_form})
def adminviewsalary(request):
    cases = Salary.objects.all()
    return render(request, 'adminviewsalary.html', {'cases': cases})
def salaryedit(request,id):
    data = Salary.objects.get(id=id)

    if request.method == 'POST':
        form1 = SalaryForm(request.POST,instance=data)
        if form1.is_valid():
            salary_instance = form1.save(commit=False)
            total_salary = (float(salary_instance.basic_salary) + float(salary_instance.hra) + float(salary_instance.da)) - float(salary_instance.pf)
            salary_instance.total_salary = total_salary
            salary_instance.save()
            return redirect('adminviewsalary')
    else:
        form1 = SalaryForm(instance=data)
    return render(request, 'salaryedit.html', {'form1': form1})

def salarydelete(request, id):

    data = Salary.objects.get(id=id)
    data.delete()
    return redirect('adminviewsalary')


def adminviewattendance(request):

    staff_id = request.session.get('staff_id')
    staff = Staff.objects.get(loginid__id=staff_id)

    today = date.today()
    month = today.month
    year = today.year

    cal = calendar.monthcalendar(year, month)

    attendance = Attendance.objects.filter(
        staff_id=staff,
        date__month=month,
        date__year=year
    )

    attendance_dict = {}

    for a in attendance:
        attendance_dict[a.date.day] = a.attendance_status

    present_count = attendance.filter(attendance_status="Present").count()
    absent_count = attendance.filter(attendance_status="Absent").count()

    total_working_days = present_count + absent_count

    calendar_with_status = []
    for week in cal:
        week_list = []
        for day in week:
            if day == 0:
                week_list.append((0, None))
            else:
                status = attendance_dict.get(day, None)
                week_list.append((day, status))
        calendar_with_status.append(week_list)

    context = {
        'calendar': calendar_with_status,
        'attendance_dict': attendance_dict,
        'present_count': present_count,
        'absent_count': absent_count,
        'total_working_days': total_working_days,
    }

    return render(request,'staffattendenceview.html',context)


def promote_staff(request, staff_id):
    staff = Staff.objects.get(id=staff_id)
    return render(request, 'promote_staff.html', {'staff': staff})


def confirm_promote_staff(request, staff_id):
    staff = get_object_or_404(Staff, id=staff_id)

    if request.method == "POST":
        new_designation = request.POST.get('designation')

        hierarchy = [
            'Constable',
            'Head Constable',
            'Sub Inspector',
            'Inspector',
            'Superintendent'
        ]

        # Valid selection check
        if new_designation in hierarchy:
            staff.designation = new_designation
            staff.save()

        return redirect('stafflist')



def check_promotion(request):
    staff_id = request.session.get('staff_id')
    staff = get_object_or_404(Staff, id=staff_id)

    hierarchy = [
        'Constable',
        'Head Constable',
        'Sub Inspector',
        'Inspector',
        'Superintendent'
    ]

    current_index = hierarchy.index(staff.designation)
    can_promote = current_index < len(hierarchy) - 1
    next_designation = hierarchy[current_index + 1] if can_promote else None

    return render(request, 'checkpromotion.html', { 
        'staff': staff,
        'can_promote': can_promote,
        'next_designation': next_designation
    })
def chat(request, receiver_id):
    station_id = request.session.get('station_id')
    staff_id = request.session.get('staff_id')

    if staff_id:
        sender = Login.objects.get(id=staff_id)
    elif station_id:
        sender = Login.objects.get(id=station_id)

    receiver = Login.objects.get(id=receiver_id)

    if request.method == 'POST':
        message = request.POST.get('message')
        Chat.objects.create(sender=sender, receiver=receiver, chat=message)

    chats = Chat.objects.filter(
        (Q(sender=sender) & Q(receiver=receiver)) |
        (Q(sender=receiver) & Q(receiver=sender))
    )

    return render(request, 'chat.html', {'chats': chats, 'receiver': receiver})

def chatview(request):
    doc_id = request.session.get('staff_id')
    station = get_object_or_404(Staff, loginid=doc_id)
    chats = Chat.objects.filter(Q(sender__id=doc_id) | Q(receiver__id=doc_id)).order_by('-timestamp')
    return render(request, 'chatview.html', {'chats': chats})

def chatreply(request, id):
    chat = get_object_or_404(Chat, id=id)
    if request.method == 'POST':
        form = ReplyForm(request.POST, instance=chat)
        if form.is_valid():
            form.save()
            return redirect('chatview')
    else:
        form = ReplyForm(instance=chat)
    return render(request, 'chatreply.html', {'form': form, 'chat': chat})
    