from django.db import models

class Login(models.Model):
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)
    status=models.IntegerField(default=0)  # 0-pending, 1-approved, 2-rejected
    usertype=models.CharField(max_length=50)  # 'user', 'staff', 'station'
    

    def __str__(self):
        return self.email

class User(models.Model):
    name=models.CharField(max_length=100)
    contact=models.CharField(max_length=15)
    loginid=models.ForeignKey(Login, on_delete=models.CASCADE,null=True,blank=True)



class Stationregistration(models.Model):
    addressline1=models.CharField(max_length=100)
    addressline2=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    pincode=models.CharField(max_length=6)
    loginid=models.ForeignKey(Login, on_delete=models.CASCADE,null=True,blank=True)

class Staff(models.Model):
    staffid=models.CharField(max_length=100)
    staffname=models.CharField(max_length=15)
    gender=models.CharField(max_length=15)
    state=models.CharField(max_length=100)
    district=models.CharField(max_length=100)
    city=models.CharField(max_length=100)
    phoneno=models.CharField(max_length=10)
    loginid=models.ForeignKey(Login, on_delete=models.CASCADE,null=True,blank=True) 
    station_id=models.ForeignKey(Stationregistration, on_delete=models.CASCADE,null=True,blank=True)
    designation=models.CharField(max_length=100,null=True,blank=True) 

class Caseregistration(models.Model):
    case= models.CharField(max_length=100)
    description= models.CharField(max_length=100)
    occurence_date= models.DateField()
    occurrence_time= models.TimeField()
    currentdate= models.DateField(auto_now_add=True)
    loginid=models.ForeignKey(User, on_delete=models.CASCADE)
    stationid=models.ForeignKey(Stationregistration, on_delete=models.CASCADE,null=True,blank=True)
    status=models.IntegerField(default=0)  # 0-pending,1-approved,2-rejected


class fir(models.Model):
    year = models.CharField(max_length=10)
    fir_no = models.CharField(max_length=20)
    act = models.CharField(max_length=200)
    sections = models.CharField(max_length=200)
    day = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    complainant_name = models.CharField(max_length=100)
    address = models.TextField()
    accused_details = models.TextField()
    stolen_property = models.TextField()
    info_received = models.CharField(max_length=200)
    gd_entry = models.CharField(max_length=200)
    info_type = models.CharField(max_length=100)
    section = models.CharField(max_length=100)
    distance = models.CharField(max_length=100)
    beat_no= models.CharField(max_length=100)
    ps_name = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    guardian_name = models.CharField(max_length=100)
    dob = models.DateField(null=True, blank=True)
    nationality = models.CharField(max_length=100)
    passport = models.CharField(max_length=100)
    passport_issue = models.CharField(max_length=100)
    passport_place = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    complaint_address = models.TextField()
    delay_reason = models.TextField()
    stationid=models.ForeignKey(Stationregistration, on_delete=models.CASCADE,null=True,blank=True)
    caseid=models.ForeignKey(Caseregistration, on_delete=models.CASCADE,null=True,blank=True)

class Case_status(models.Model):
    caseid=models.ForeignKey(Caseregistration, on_delete=models.CASCADE,null=True,blank=True)
    status=models.TextField()  # 'Pending', 'Approved', 'Rejected'
    currentdate= models.DateField(auto_now_add=True)
    station_id=models.ForeignKey(Stationregistration, on_delete=models.CASCADE,null=True,blank=True)
    
class Criminallist(models.Model):
    Photo = models.FileField(upload_to='criminal_photos/')
    Criminal_Name = models.CharField(max_length=100)
    Criminal_History = models.TextField()
    Staff_ID = models.ForeignKey(Staff, on_delete=models.CASCADE,null=True,blank=True)

class Attendance(models.Model):
    staff_id = models.ForeignKey(Staff, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
  # 'Present' or 'Absent'
    time=models.TimeField(auto_now_add=True)
    attendance_status = models.CharField(max_length=10,null=True, blank=True)  #
     # 'Present' or 'Absent'

class Salary(models.Model):
    designation = models.CharField(max_length=100)
    basic_salary = models.CharField(max_length=100000)
    hra = models.CharField(max_length=100000)
    da = models.CharField(max_length=100000)
    pf= models.CharField(max_length=100000)
    total_salary = models.CharField(max_length=1000000)

class Chat(models.Model):
    sender = models.ForeignKey(Login, on_delete=models.CASCADE,related_name='send_messages')
    receiver = models.ForeignKey(Login, on_delete=models.CASCADE,related_name='received_messages')
    chat = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    reply = models.TextField(max_length=500, null=True, blank=True)



    

    
