from django.db import models
from ckeditor.fields import RichTextField
class person(models.Model):
# Create your models here.
       first_name=models.CharField(max_length=30)
       last_name=models.CharField(max_length=30)
 



class FAQ(models.Model):
    ques=models.TextField()
    answer=models.TextField()

class cyber_attacks(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    link=models.URLField()
    def _str_(self):
        return self.title

class latest_news(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    date=models.DateField()
    def _str_(self):
        return self.title

class security_threats(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    def _str_(self):
        return self.name

class lawyer(models.Model):
    name=models.CharField(max_length=50)
    contact=models.IntegerField()
    address=models.TextField()
    firm=models.CharField(max_length=30)
    image=models.ImageField(upload_to="data",blank=True)
    experience=models.CharField(max_length=100)
    info=models.TextField()
    email=models.EmailField()
    map1=models.TextField()
    def _str_(self):
        return self.name

class laws(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    def _str_(self):
        return self.name

class tips(models.Model):
    title=models.CharField(max_length=200)
    image=models.ImageField(upload_to="data",blank=True)
    description=models.TextField()
    def _str_(self):
        return self.title

class alerts(models.Model):
    name=models.CharField(max_length=200)
    description=models.TextField()
    infection_mechanism=models.TextField()
    image=models.ImageField(upload_to="data",blank=True)
    indicator_of_compromise=RichTextField(blank=True,null=True)
    recommendations=models.TextField()
    references=models.TextField()
    def _str_(self):
        return self.name

class security_tips(models.Model):
    title=models.CharField(max_length=200)
    docs=models.FileField()
    def _str_(self):
        return self.title   


class mycont(models.Model):
    message=models.TextField()
    email=models.EmailField()
    name=models.CharField(max_length=200)
    phno= models.TextField() 

    

class user_register(models.Model):
      image=models.ImageField(upload_to="data",blank=True)
      name=models.CharField(max_length=200)
      gen=models.CharField(max_length=20,null=True,blank=True)
      email=models.EmailField()
      password=models.CharField(max_length=40)
      contact=models.TextField(max_length=30,blank=True,null=True)
      DOB=models.TextField(max_length=10,blank=True,null=True)
      pincode=models.TextField(max_length=6,blank=True,null=True)
      address=models.CharField(max_length=30,blank=True,null=True)
      def _str_(self):
        return self.name   

class ChatMessage(models.Model):
    user=models.CharField(max_length=100)
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)



class myreview(models.Model):
    title=models.CharField(max_length=200)
    detail=models.TextField()
    def _str_(self):
        return self.title

class myhelpandsupport(models.Model):
    issue=models.CharField(max_length=200)
    description=models.TextField()
    email=models.EmailField(default="example@gmail.com")
    def _str_(self):
        return self.issue


