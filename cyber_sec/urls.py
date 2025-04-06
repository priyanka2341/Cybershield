"""
URL configuration for cyber_sec project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from cyberapp import views

from django.conf import settings
from django.contrib.staticfiles.urls import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns




urlpatterns = [
    path("admin/", admin.site.urls),
    path('cont',views.cont,name="cont"),
    path('',views.index,name="index"),
    path('base',views.base,name="base"),
    path('reg',views.reg,name="reg"),
    path('login',views.login,name="login"),
    path('sidebar',views.sidebar,name="sidebar"),
    path('changepass',views.changepass,name="changepass"),
    path('userprof',views.userprof,name="userprof"),
    path('editprof',views.editprof,name="editprof"),
    path('logout',views.logout,name="logout"),
    path('helpnsup',views.helpnsup,name="helpnsup"),
    path('review',views.review,name="review"),
    path('forget',views.forget,name="forget"),
    path('allalert',views.allalert,name="allalert"), 
    path('allcyber_attacks',views.allcyber_attacks,name="allcyber_attacks"),
    path('allfaq',views.allfaq,name="allfaq"),
    path('alllaws',views.alllaws,name="alllaws"),
    path('alllawyer',views.alllawyer,name="alllawyer"),
    path('allnews',views.allnews,name="allnews"),
    path('allsecurity_tips',views.allsecurity_tips,name="allsecurity_tips"),
    path('allthreats',views.allthreats,name="allthreats"),
    path('alltips',views.forget,name="alltips"),
    path('privacypolicy',views.privacypolicy,name="privacypolicy"),  
    path('detailalert/<int:id>',views.detailalert,name="detailalert"),  
    path('urlscan',views.urlscan,name="urlscan"),  
    path('newsapi',views.newsapi,name="newsapi"), 
    path('filescan',views.filescan,name="filescan"),  
    path('filescanresult',views.filescanresult,name="filescanresult"),  
    path('urlscanresult',views.urlscan,name="urlscanresult"), 
    path('dscanresult',views.domainscan,name="dscanresult"), 
    path('domainscan',views.domainscan,name="domainscan"),
    path('domain_unsafe', views.domainscan, name='domain_unsafe'),
    path('ipscan',views.ipscan,name="ipscan"),
    path('ipscan_unsafe',views.ipscan,name="ipscan_unsafe"),
    path('ipscanresult',views.ipscan,name="ipscanresult"),
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),
    path('about', views.about, name='about'),
    path('whoisscan', views.whoisscan, name='whoisscan'),
    path('rangescanresult', views.rangescan, name='rangescanresult'),
    path('rangescan', views.rangescan, name='rangescan'),
    path('quickscan', views.quickscan, name='quickscan'),
    path('quickscanresult', views.quickscan, name='quickscanresult'),
    path('particularscan', views.particularscan, name='particularscan'),
    path('url_unsafe', views.urlscan, name='url_unsafe'),
    path('chat/', views.chat, name='chat'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('bannergrab', views.bannergrab, name='bannergrab'),
    path('bgrabresult', views.bgrabresult, name='bgrabresult'),
    path('text_encryption', views.text_encrypt, name='text_encryption'),
    path('text_encryption_res', views.text_encryption_res, name='text_encryption_res'),
    path('text_decryption', views.text_decryption, name='text_decryption'),
    path('text_decryption_res', views.text_decryption_res, name='text_decryption_res'),
    path('malwarenews',views.malwarenews,name='malwarenews'),
    path('securitynews',views.securitynews,name='securitynews'),
    path('databreach',views.databreach,name='databreach'),
    path('cyberattack',views.cyberattack,name='cyberattack'),
    path('verifyotp',views.verifyotp,name='verifyotp'),
    path('phishinglist',views.phishinglist,name='phishinglist'),
]




urlpatterns+=staticfiles_urlpatterns()
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)