from contextlib import _RedirectStream
from django.shortcuts import render,redirect
from cyberapp.models import *
from django.conf import settings
from django.core.mail import send_mail
from datetime import date
from datetime import timedelta
from newsapi.newsapi_client import NewsApiClient
import pandas as pd
import random

# Create your views here.

def index(request):
    if request.method=='POST':
        x=mycont()
        x.message=request.POST.get('message')
        x.phno=request.POST.get('ph')
        x.email=request.POST.get('em')
        x.name=request.POST.get('nm')
        print("name ",x.phno)
        print("cont",request.POST.get('ph'))
        x.save()
        ema=request.POST.get('em')
        subject="Contact Response"
        message="Your Message has been sent. You will be contacted by our team shortly."
        email_from=settings.EMAIL_HOST_USER
        recipient_list=[ema]
        send_mail(subject,message,email_from,recipient_list)
        msg="message sent successfully"
        return render(request,'index.html',{'msg':msg})
    else:
        return render(request,'index.html')

def base(request):
    return render(request,'base.html')

def cont(request):
    if request.method=='POST':
        x=mycont()
        x.message=request.POST.get('message')
        x.phno=request.POST.get('ph')
        x.email=request.POST.get('em')
        x.name=request.POST.get('nm')
        x.save()
        ema=request.POST.get('em')
        subject="Contact Response"
        message="Your Message has been sent. You will be contacted by our team shortly."
        email_from=settings.EMAIL_HOST_USER
        recipient_list=[ema]
        send_mail(subject,message,email_from,recipient_list)
        msg="message sent successfully"
        return render(request,'cont.html',{'msg':msg})
    else:
        return render(request,'cont.html')

def reg(request):
    if request.method=="POST":
        n=request.POST.get('nm')
        e=request.POST.get('em')
        p=request.POST.get('pw')
        c=request.POST.get('cpw')
        if user_register.objects.filter(email=e).exists():
            msg="email Id is already exists"
            return render(request,'reg.html',{'msg':1})
        else:
            if p==c:
                x=user_register()
                x.name=n
                x.email=e
                x.password=p
                x.save()
                msg="User successfully register"
                return render(request,'reg.html',{'msg':msg})
            else:
                msg="pass and c-pass doesn't match"
                return render(request,'reg.html',{'msg':msg})
    else:
       return render(request,'reg.html')
    

def login(request):
     if request.method=="POST":
         e=request.POST.get('em')
         p=request.POST.get('pw')
         user=user_register.objects.filter(email=e, password=p)
         if len(user)>0:
             request.session['em']=e
             print(request.session['em'])
             return redirect('/userprof')
         else:
             return render(request,'signin.html',{'msg':"invalid username"})
     else:
         return render(request,'signin.html')    
     

def sidebar(request):
    return render(request,'sidebar.html')      


def userprof(request):
    if not request.session.has_key('em'):
        return redirect ('/signin')
    expert=user_register.objects.get(email=request.session['em'])  
    return render(request,'userprof.html',{'expert':expert})

def changepass(request):
    if not request.session.has_key('em'):
        return redirect ('/signin')  
    if request.method=="POST":
        o=request.POST.get('op')
        n=request.POST.get('np')
        c=request.POST.get('cp')
        if n==c:
            expert=user_register.objects.get(email=request.session['em'])
            p=expert.password
            if p==o:
                expert.password=n
                expert.save()
                msg="Password changed successfully."
                return render(request,'changepass.html',{'msg':msg})
            else:
                msg="Enter correct old password."
                return render(request,'changepass.html',{'msg':msg})
        else:
            msg="new password does not match with confirm password"
            return render(request,'changepass.html',{'msg':msg})
    else:
        return render(request,'changepass.html')      

def editprof(request):
    expert=user_register.objects.get(email=request.session['em'])
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=='POST':
        if 'im' in request.FILES:
            expert.name=request.POST.get('nm')
            expert.gen=request.POST.get('gen')
            expert.email=request.POST.get('em')
            expert.contact=request.POST.get('ph')
            expert.pincode=request.POST.get('pin')
            expert.DOB=request.POST.get('dob')
            expert.address=request.POST.get('ad')
            image_file = request.FILES['im']
            expert.image=image_file
        else:
            expert.name=request.POST.get('nm')
            expert.gen=request.POST.get('gen')
            expert.email=request.POST.get('em')
            expert.contact=request.POST.get('ph')
            expert.pincode=request.POST.get('pin')
            expert.DOB=request.POST.get('dob')
            expert.address=request.POST.get('ad')
        expert.save()
        print("Changes successfully made")
        return redirect('/userprof')
    else:
        return render(request,'editprof.html',{'expert':expert})       
    

def logout(request):
    if not request.session.has_key('em'):
        return redirect ('/login')  
    del request.session['em'] 
    return redirect('/login') 

def helpnsup(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=="POST":
        x=myhelpandsupport()
        x.email=request.session['em']
        x.issue=request.POST.get('is')
        x.description=request.POST.get('elab')
        x.save()
        return render(request,'helpnsup.html',{'msg':"request submitted successfully"})
    else:
        return render(request,'helpnsup.html')


def review(request):    
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=="POST":
        x=myreview()
        x.title=request.POST.get('tt')
        x.detail=request.POST.get('dt')
        x.save()
        return render(request,'review.html',{'msg':"Review Successfully Submitted"})
    else:
        return render(request,'review.html')

    
def privacypolicy(request):
    if not request.session.has_key('em'):
        return redirect ('/login') 
    return render(request,'privacypolicy.html')     
    
def forget(request):
    if(request.method=="POST"):
        em=request.POST.get('em')
        expert=user_register.objects.filter(email=em)
        if (len(expert))>0:
            password=expert[0].password
            subject="Password"
            message="Welcome...Your password is"+password
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[em]
            send_mail(subject,message,email_from,recipient_list)
            res="Your password sent to your respective email acount"
            return render(request,'forget.html',{'rest':res})   
        else:
            res="This email is not registered"
            return render(request,'forget.html',{'rest':res})
    else:
        return render(request,'forget.html')    
    

def allalert(request):
    data=alerts.objects.all()
    return render(request,'allalert.html',{'data':data})    

def allcyber_attacks(request):
    data=cyber_attacks.objects.all()
    return render(request,'allcyber_attacks.html',{'data':data})

def allfaq(request):
    data=FAQ.objects.all()
    return render(request,'allfaq.html',{'data':data})

def alllaws(request):
    data=laws.objects.all()
    return render(request,'alllaws.html',{'data':data})

def alllawyer(request):
    data=lawyer.objects.all()
    return render(request,'alllawyer.html',{'data':data})

def allnews(request):
    data=latest_news.objects.all()
    return render(request,'allnews.html',{'data':data})

def allsecurity_tips(request):
    data=security_tips.objects.all()
    return render(request,'allsecurity_tips.html',{'data':data})

def allthreats(request):
    data=security_threats.objects.all()
    return render(request,'allthreats.html',{'data':data})

def alltips(request):
    data=tips.objects.all()
    return render(request,'alltips.html',{'data':data})

def detailalert(request,id):
    data=alerts.objects.get(id=id)
    data1=alerts.objects.all()
    return render(request,'detailalert.html',{'i':data,'data1':data1})   


def ipscan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=='POST':
        n=request.POST.get('ip')
        url = "https://www.virustotal.com/api/v3/ip_addresses/" + n

        headers = {
            "accept": "application/json",
            "x-apikey": "fb73b84c39d71e84c4c3bdae5a22d492b64d408bf4904715dfde755d3e29a23d"
        }
         
        response = requests.request("GET",url, headers=headers) 
        if response.status_code == 200:
            code_status="IP exists"
            decodedResponse = json.loads(response.text)
            k = decodedResponse['data']['attributes']

             # Check and handle each attribute individually
            d= k.get('last_analysis_results', {})
            clean_count = 0
            total_count = len(d)
            for engine_name, engine_data in d.items():
                result = engine_data.get('result')
                if result == 'clean':
                    clean_count += 1

            clean_percentage = (clean_count / total_count) * 100 if total_count != 0 else 0

            safe_w = "Safe To Use" if clean_percentage > 40 else "Not Safe"

            
            # Extract 'last_https_certificate' subkey pairs
            last_https_certificate = k.get("last_https_certificate", {})
            issuer = last_https_certificate.get("issuer", {})
            validity = last_https_certificate.get("validity", {})

            hcdate_t = k.get('last_https_certificate_date', "")
            hcdate=""
            if hcdate_t:
                hcdate = datetime.datetime.utcfromtimestamp(hcdate_t).strftime('%d-%m-%Y ')
            lmdate_t = k.get('last_modification_date', "")
            lmdate=""
            if lmdate_t:
                lmdate = datetime.datetime.utcfromtimestamp(lmdate_t).strftime('%d-%m-%Y')
            
            ladate_t = k.get('last_analysis_date', "")
            ladate=""
            if ladate_t:
                ladate = datetime.datetime.utcfromtimestamp(ladate_t).strftime('%d-%m-%Y')

            cou = k.get('country', "")
            who = k.get('whois', "")
            las = k.get('last_analysis_stats', "")
            lhc = k.get( "last_https_certificate" ,"")
            own= k.get('as_owner', "")


            return render(request,
                          'ipscanresult.html',
                          {'l': d,
                           'hcd': hcdate,
                           'lmd': lmdate,
                           'cou': cou,
                           'who': who,
                           'las': las,
                           'lhc': lhc,
                           'own':own,
                           'lad':ladate ,
                           'code_status': code_status,
                           'safe_word': safe_w,
                           'submittedip':n,
                           'issuer': issuer,  # Pass the list of tuples to the template
                           'validity': validity,
                           })
        elif response.status_code == 404:
            # URL not found in VirusTotal database
            return render(request, 'ipscan_unsafe.html',{'n':n})
        else:
            # Handle other status codes if needed
            return HttpResponseServerError("Error: Failed to retrieve domain information.")
    
    else:
          
            return render(request,'ipscan.html')  

import base64  
import json
import requests
from django.http import HttpResponseServerError
import datetime

def domainscan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=='POST':
        n=request.POST.get('domain')
        url = "https://www.virustotal.com/api/v3/domains/"+str(n)

        headers = {
            "accept": "application/json",
            "x-apikey": "fb73b84c39d71e84c4c3bdae5a22d492b64d408bf4904715dfde755d3e29a23d"
        }
        response = requests.request("GET",url, headers=headers)
        if response.status_code == 200:
            code_status="Domain exists"
            decodedResponse = json.loads(response.text)
            k = decodedResponse['data']['attributes']

             # Check and handle each attribute individually
            d= k.get('last_analysis_results', {})
            clean_count = 0
            total_count = len(d)
            for engine_name, engine_data in d.items():
                result = engine_data.get('result')
                if result == 'clean':
                    clean_count += 1

            clean_percentage = (clean_count / total_count) * 100 if total_count != 0 else 0

            safe_w = "Safe To Use" if clean_percentage > 70 else "Not Safe"
            
            # Extract 'last_https_certificate' subkey pairs
            last_https_certificate = k.get("last_https_certificate", {})
            issuer = last_https_certificate.get("issuer", {})
            validity = last_https_certificate.get("validity", {})

            hcdate_t = k.get('last_https_certificate_date', "")
            hcdate=""
            if hcdate_t:
                hcdate = datetime.datetime.utcfromtimestamp(hcdate_t).strftime('%d-%m-%Y ')
            drdate_t = k.get('last_dns_records_date', "")
            drdate=""
            if drdate_t:
                drdate = datetime.datetime.utcfromtimestamp(drdate_t).strftime('%d-%m-%Y')
            
            crdate_t = k.get('creation_date', "")
            crdate=""
            if crdate_t:
                crdate = datetime.datetime.utcfromtimestamp(crdate_t).strftime('%d-%m-%Y')

            cat = k.get('categories', "")
            reg = k.get('registrar', "")
            las = k.get('last_analysis_stats', "")
            lhc = k.get( "last_https_certificate" ,"")
            pr= k.get('popularity_ranks', "")


            return render(request,
                          'dscanresult.html',
                          {'l': d,
                           'hcd': hcdate,
                           'drd': drdate,
                           'cat': cat,
                           'reg': reg,
                           'las': las,
                           'lhc': lhc,
                           'pr':pr,
                           'crd':crdate ,
                           'code_status': code_status,
                           'safe_word': safe_w,
                           'submitteddom':n,
                           'issuer': issuer,  # Pass the list of tuples to the template
                           'validity': validity,
                           })
        elif response.status_code == 404:
            # URL not found in VirusTotal database
            return render(request, 'domain_unsafe.html',{'n':n})
        else:
            error_message = "Error: Failed to retrieve domain information.<br>Enter correct domain details."
            formatted_error_message = f"<h1><center>{error_message}</center></h1>"
            return HttpResponseServerError(formatted_error_message)
    else:
        return render(request,'domainscan.html')
    

def urlscan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method == 'POST':
        # Code to fetch URL scan data from VirusTotal API
        n = request.POST.get('urll')
        target_url = n
        url_id = base64.urlsafe_b64encode(target_url.encode()).decode().strip("=")

        url = "https://www.virustotal.com/api/v3/urls/" + url_id

        API_KEY = 'fb73b84c39d71e84c4c3bdae5a22d492b64d408bf4904715dfde755d3e29a23d'

        headers = {
             "accept": "application/json",
             "x-apikey": API_KEY
        }
        response = requests.request("GET", url, headers=headers)
        
        # Check if the response is successful (status code 200)
        if response.status_code == 200:
            code_status="URL exists"
            decodedResponse = json.loads(response.text)
            k = decodedResponse['data']['attributes']
            
            # Check and handle each attribute individually
            r = k.get('last_analysis_results', {})
            clean_count = 0
            total_count = len(r)
            print(total_count)
            for engine_name, engine_data in r.items():
                result = engine_data.get('result')
                if result == 'clean':
                    clean_count += 1

            clean_percentage = (clean_count / total_count) * 100 if total_count != 0 else 0

            fsdate_t = k.get('first_submission_date', "")
            fsdate=""
            if fsdate_t:
                fsdate = datetime.datetime.utcfromtimestamp(fsdate_t).strftime('%d-%m-%Y ')
            LAdate_t = k.get('last_analysis_date', "")
            LAdate=""
            if LAdate_t:
                LAdate = datetime.datetime.utcfromtimestamp(LAdate_t).strftime('%d-%m-%Y')

            Eurl = k.get('last_final_url', "")
            outgoing = k.get('outgoing_links', "")
            tag = k.get('tags', "")
            title = k.get('title', "")
            laststats = k.get('last_analysis_stats', "")

            safe_word="unsafe"
            safe_word = "Safe To Use" if clean_percentage > 75 else ""

            return render(request,
                          'urlscanresult.html',
                          {'l': r,
                           'fd': fsdate,
                           'lad': LAdate,
                           'Effectiveurl': Eurl,
                           'outgoinglink': outgoing,
                           'tagss': tag,
                           'tt': title,
                           'submittedurl': target_url,
                           'lst': laststats,
                           'code_status': code_status,
                           'safe_word': safe_word,
                           })
        elif response.status_code == 404:
            # URL not found in VirusTotal database
            return render(request, 'url_unsafe.html',{'target_url':target_url})
        else:
            # Handle other status codes if needed
            return HttpResponseServerError("Error: Failed to retrieve URL information.")
    else:
        return render(request,'urlscan.html')





def newsapi(request):
    newsapi=NewsApiClient(api_key='e3779e72f72a499d96faa55d61dd4d90')
    json_data=newsapi.get_everything(q='cybersecurity',language='en',from_param=str(date.today() - datetime.timedelta(days=29)),to=str(date.today()),page_size=18,page=1,sort_by="relevancy")
    k=json_data['articles']
    return render(request,'newsapi.html',{'k':k})

def filescanresult(request):
     return render(request,'filescanresult.html')


import os
import time
import json
import virustotal3.core

def filescan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=='POST':
        #API_KEY = os.environ['d6e8ddc0f68b12f65e414433c94e36bf26892c600e68727f13dbf68947242ad1']   api key two
        API_KEY='fb73b84c39d71e84c4c3bdae5a22d492b64d408bf4904715dfde755d3e29a23d' #api key 1
        vt = virustotal3.core.Files('fb73b84c39d71e84c4c3bdae5a22d492b64d408bf4904715dfde755d3e29a23d')
        f= request.FILES['file'] # here you get the files needed
        handle_uploaded_file(f,f.name)
        vt.upload(f.name)
        response = vt.upload(f.name)
        analysis_id = response['data']['id']
        print('Analysis ID: {}'.format(analysis_id))
        results = virustotal3.core.get_analysis(API_KEY, analysis_id)
        status = results['data']['attributes']['status']

        print('Waiting for results...')
        while 'completed' not in status:
            results = virustotal3.core.get_analysis(API_KEY, analysis_id)
            status = results['data']['attributes']['status']
            print('Current status: {}'.format(status))
            time.sleep(10)
  
        results = virustotal3.core.get_analysis(API_KEY, analysis_id)
        res=json.dumps(results, indent=4, sort_keys=True)
        print(json.dumps(results, indent=4, sort_keys=True))
        res=json.dumps(results, indent=4, sort_keys=True)
        print(json.dumps(results, indent=4, sort_keys=True))
        print(results['data']['attributes']['results'])
        k=results['data']['attributes']['results']
        size=results['meta']['file_info']['size']
        size_byte = size * 1024
        fl_date=results['data']['attributes']['date']
        fldate=""
        if fl_date:
            fldate = datetime.datetime.utcfromtimestamp(fl_date).strftime('%d-%m-%Y ')

        stats=results['data']['attributes']['stats']


        import pandas as pd
        l=[]
        for x in k:
            print(x,k[x]['category'])
            l.append([x,k[x]['category']])
        
        return render(request,
                          'filescanresult.html',
                          {'k': k,
                           'l': l,
                           'res': res,
                           'status':status, 
                           'fldate':fldate  ,   
                           'stats':stats,    
                           'size_byte':size_byte,
                          
                           })
    else:
         return render(request,'filescan.html')

def handle_uploaded_file(f,name):
    destination = open(name, 'wb+')
    for chunk in f.chunks():
        destination.write(chunk)
    destination.close()
    
            
def signin(request):
    if request.method=="POST":
        em=request.POST.get('em')
        print(em)
        pas=request.POST.get('pw')
        print(pas)
        expert=user_register.objects.filter(email=em, password=pas)
        if len(expert)>0:
            request.session['em']=em
            print("before redirection")
            return redirect('/dashboard')
        else:
            return render(request,'signin.html',{'msg':"Enter valid email id or password"})
    else:
        return render(request,'signin.html')

 
'''def signup(request):
	if request.method=="POST":
		n=request.POST.get('nm')
		ema=request.POST.get('em')
		pas=request.POST.get('pw')
		cpas=request.POST.get('cpw')
		if user_register.objects.filter(email=ema).exists():
			return render(request,'signin.html',{'msg':1})
		else:
			if pas==cpas:
				user=user_register()
				user.name=n
				user.email=ema
				user.password=pas
				user.confirmpassword=pas
				user.save()
				return redirect('/signin')
			else:
				msg="password and confirm password doesnt match"
				return render(request,'signin.html',{'msg':3})
	else:
		return render(request,'signin.html')    '''
     

def about(request):
    return render(request,'about.html')    



'''
from .models import ChatMessage
from django.http import JsonResponse
import json
import spacy
nlp = spacy.load('en_core_web_md')
def sentence_similarity(sentence1, sentence2):
    # Process the sentences using spaCy
    #nlp = spacy.load('en_core_web_md')

    doc1 = nlp(sentence1)
    doc2 = nlp(sentence2)
   
    # Compute the similarity between the two sentences
    similarity_score = doc1.similarity(doc2)
   
    return similarity_score

def get_bot_response(user_message):
    # Simple question and answer pairs
    qa_pairs = {
        "What is your name?": "I am a chatbot.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "cybersecurity":"pta nhi",
        "hello":"hey! what can i help you with",
        "What is your name?": "I am Luna, a chatbot to provide you answer to your questions.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "What time is it?": "The current time is [current time].",
        "Where are you located?": "I exist  in the digital realm, accessible wherever you are.",
        "Do you have siblings?": "As an AI, I don't have siblings in the traditional sense.",
        "Tell me a joke.": "Sure! Why don't scientists trust atoms? Because they make up everything!",
        "How old are you?": "I don't age like humans do, but I'm constantly learning and updating.",
        "What languages do you speak?": "I can communicate in multiple languages, including English.",
        "Can you sing?": "I can't sing like a human, but I can provide song lyrics or help you find music.",
        "Tell me about yourself.": "I'm Luna, a chatbot designed to assist you with information and answers to your questions.",
        "What's your favorite food?": "As an AI, I don't have preferences, but I can help you find recipes or recommend restaurants.",
        "How do you learn?": "I learn from the interactions and questions I receive, as well as from the vast amount of data I'm trained on.",
        "Are you self-aware?": "I'm aware in the sense that I can process information and respond to queries, but I don't possess consciousness or emotions.",
        "What's the capital of Brazil?": "The capital of Brazil is Brasília.",
        "what is cybersecurity?":"pta nhi",
        "How do I cook pasta?": "Cooking pasta involves boiling water, adding pasta, and cooking until al dente. Would you like a detailed recipe?",
        "What's the tallest mountain in the world?": "Mount Everest is the tallest mountain above sea level, standing at 29,032 feet (8,849 meters).",
        "What is malware?": "Malware, short for malicious software, refers to any software intentionally designed to cause damage to a computer, server, client, or computer network.",
        "What is phishing?": "Phishing is a type of cyber attack where attackers masquerade as a trustworthy entity to deceive individuals into providing sensitive information such as usernames, passwords, and financial details.",
        "How can I protect my computer from viruses?": "You can protect your computer from viruses by installing reputable antivirus software, keeping your operating system and applications up to date, being cautious of email attachments and downloads from untrusted sources, and regularly scanning your system for malware.",
        "What is encryption?": "Encryption is the process of converting data into a code to prevent unauthorized access. It ensures that only authorized parties can access and read the data, even if it's intercepted during transmission.",
        "What are some common signs of a cyber attack?": "Common signs of a cyber attack include unusual network activity, unexpected system slowdowns, unauthorized access to accounts, changes in system settings without user intervention, and the presence of unknown files or software on your system.",
        "What is a firewall?": "A firewall is a network security device or software that monitors and controls incoming and outgoing network traffic based on predetermined security rules. It acts as a barrier between a trusted internal network and untrusted external networks, such as the internet, to prevent unauthorized access and protect against cyber threats.",
        "What is two-factor authentication (2FA)?": "Two-factor authentication is a security mechanism that requires users to provide two different authentication factors to verify their identity before granting access to an account or system. These factors typically include something the user knows (e.g., a password) and something the user has (e.g., a smartphone for receiving a one-time code).",
        "What is a DDoS attack?": "A DDoS (Distributed Denial of Service) attack is a malicious attempt to disrupt the normal traffic of a targeted server, service, or network by overwhelming it with a flood of internet traffic. This renders the targeted resource inaccessible to legitimate users.",
        "How can I create a strong password?": "To create a strong password, use a combination of uppercase and lowercase letters, numbers, and special characters. Avoid using easily guessable information such as birthdays or common words. Additionally, consider using a passphrase or a password manager to generate and manage complex passwords.",
        "What is a data breach?": "A data breach occurs when unauthorized individuals gain access to sensitive or confidential information without the consent of the data owner. This can result in the exposure, theft, or misuse of personal, financial, or corporate data.",
        # Add more question and answer pairs as needed
        # Dictionary containing predefined question-answer pairs
        # Add more question and answer pairs as needed
    }

    # Check if the user's message matches a predefined question
    for question, answer in qa_pairs.items():
        print("user_message",user_message)
        if user_message.lower() in question.lower():
            print("anser is",answer)
            return answer

    # If no matching question is found, use a default response
    return "I'm sorry, I don't understand that question."

def get_bot_response1(user_message):

    # Simple question and answer pairs
    qa_pairs = {
    "hello":"hey",
        "What is your name?": "I am a chatbot.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "cybersecurity":"pta nhi",
        "hello":"hey! what can i help you with",
        "What is your name?": "I am Luna, a chatbot to provide you answer to your questions.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "What time is it?": "The current time is [current time].",
        "Where are you located?": "I exist  in the digital realm, accessible wherever you are.",
        "Do you have siblings?": "As an AI, I don't have siblings in the traditional sense.",
        "Tell me a joke.": "Sure! Why don't scientists trust atoms? Because they make up everything!",
        "How old are you?": "I don't age like humans do, but I'm constantly learning and updating.",
        "What languages do you speak?": "I can communicate in multiple languages, including English.",
        "Can you sing?": "I can't sing like a human, but I can provide song lyrics or help you find music.",
        "Tell me about yourself.": "I'm Luna, a chatbot designed to assist you with information and answers to your questions.",
        "What's your favorite food?": "As an AI, I don't have preferences, but I can help you find recipes or recommend restaurants.",
        "How do you learn?": "I learn from the interactions and questions I receive, as well as from the vast amount of data I'm trained on.",
        "Are you self-aware?": "I'm aware in the sense that I can process information and respond to queries, but I don't possess consciousness or emotions.",
        "What's the capital of Brazil?": "The capital of Brazil is Brasília.",
        "what is cybersecurity?":"pta nhi",
        "How do I cook pasta?": "Cooking pasta involves boiling water, adding pasta, and cooking until al dente. Would you like a detailed recipe?",
        "What's the tallest mountain in the world?": "Mount Everest is the tallest mountain above sea level, standing at 29,032 feet (8,849 meters).",
        "What is malware?": "Malware, short for malicious software, refers to any software intentionally designed to cause damage to a computer, server, client, or computer network.",
        "What is phishing?": "Phishing is a type of cyber attack where attackers masquerade as a trustworthy entity to deceive individuals into providing sensitive information such as usernames, passwords, and financial details.",
        "How can I protect my computer from viruses?": "You can protect your computer from viruses by installing reputable antivirus software, keeping your operating system and applications up to date, being cautious of email attachments and downloads from untrusted sources, and regularly scanning your system for malware.",
        "What is encryption?": "Encryption is the process of converting data into a code to prevent unauthorized access. It ensures that only authorized parties can access and read the data, even if it's intercepted during transmission.",
        "What are some common signs of a cyber attack?": "Common signs of a cyber attack include unusual network activity, unexpected system slowdowns, unauthorized access to accounts, changes in system settings without user intervention, and the presence of unknown files or software on your system.",
        "What is a firewall?": "A firewall is a network security device or software that monitors and controls incoming and outgoing network traffic based on predetermined security rules. It acts as a barrier between a trusted internal network and untrusted external networks, such as the internet, to prevent unauthorized access and protect against cyber threats.",
        "What is two-factor authentication (2FA)?": "Two-factor authentication is a security mechanism that requires users to provide two different authentication factors to verify their identity before granting access to an account or system. These factors typically include something the user knows (e.g., a password) and something the user has (e.g., a smartphone for receiving a one-time code).",
        "What is a DDoS attack?": "A DDoS (Distributed Denial of Service) attack is a malicious attempt to disrupt the normal traffic of a targeted server, service, or network by overwhelming it with a flood of internet traffic. This renders the targeted resource inaccessible to legitimate users.",
        "How can I create a strong password?": "To create a strong password, use a combination of uppercase and lowercase letters, numbers, and special characters. Avoid using easily guessable information such as birthdays or common words. Additionally, consider using a passphrase or a password manager to generate and manage complex passwords.",
        "What is a data breach?": "A data breach occurs when unauthorized individuals gain access to sensitive or confidential information without the consent of the data owner. This can result in the exposure, theft, or misuse of personal, financial, or corporate data.",
        # Add more question and answer pairs as needed
        # Dictionary containing predefined question-answer pairs
        # Add more question and answer pairs as needed
    }

    # Check if the user's message matches a predefined question
    for question, answer in qa_pairs.items():
        print("user_message",user_message)
        similarity_score = sentence_similarity(user_message.lower(), question.lower())
        if similarity_score>0.:
        #if user_message.lower() in question.lower():
            print("anser is",answer)
            return answer

    # If no matching question is found, use a default response
    return "I'm sorry, I don't understand that question."
def chat(request):
    if request.method == 'POST':
        # Parse the JSON content from the request body
        data = json.loads(request.body.decode('utf-8'))
       
        # Access the 'user_input' key from the JSON data
        user_message = data.get('message', '')
       
        # Now you can use user_message in your logic
        print("User Message:", user_message)
       
        #Get bot response based on user input
        bot_response = get_bot_response1(user_message)

        # Save user message to the database
        ChatMessage.objects.create(user='User', message=user_message)
        # Save bot response to the database
        ChatMessage.objects.create(user='Bot', message=bot_response)
        #bot_response=""
        return JsonResponse({'response': bot_response})
   
    messages = ChatMessage.objects.all()
    return render(request, 'chat.html', {'messages': messages})
'''


from .models import ChatMessage
from django.http import JsonResponse
import json
import spacy
nlp = spacy.load('en_core_web_md')
intents = {
    "greeting": "Hello! How can I assist you today?",
    "farewell": "Goodbye! Have a great day!",
    "cybersecurity":"no problem",
    "hello":"Hi! how can i help you today?"
    # Add more intents and responses as needed
}
def sentence_similarity(sentence1, sentence2):
    # Process the sentences using spaCy
    #nlp = spacy.load('en_core_web_md')

    doc1 = nlp(sentence1)
    doc2 = nlp(sentence2)
   
    # Compute the similarity between the two sentences
    similarity_score = doc1.similarity(doc2)
   
    return similarity_score

'''def get_bot_response(user_message):
    # Simple question and answer pairs
    qa_pairs = {
        "What is your name?": "I am a chatbot.",
        "How are you?": "I'm doing well, thank you!",
        "Who created you?": "I was created by a developer.",
        "What is the meaning of life?": "The meaning of life is subjective and varies for each person.",
        "what is cybersecurity":"pta nhi"
        # Add more question and answer pairs as needed
    }

    # Check if the user's message matches a predefined question
    for question, answer in qa_pairs.items():
        print("user_message",user_message)
        if user_message.lower() in question.lower():
            print("anser is",answer)
            return answer

    # If no matching question is found, use a default response
    return "I'm sorry, I don't understand that question.'''


def get_bot_response1(user_message):
    import google.generativeai as genai
    genai.configure(api_key="AIzaSyAYtgj0ZzVsOWxWdhWBTJ4GnjjpMsoDlo8")
    # Set up the model
    generation_config = {
    "temperature": 0.9,
    "top_p": 1,
    "top_k": 1,
    "max_output_tokens": 500,
    }

    safety_settings = [
    {
    "category": "HARM_CATEGORY_HARASSMENT",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
    "category": "HARM_CATEGORY_HATE_SPEECH",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
    "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
    "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
    "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    ]

    model = genai.GenerativeModel(model_name="gemini-1.0-pro",
                                generation_config=generation_config,
                                safety_settings=safety_settings)

    convo = model.start_chat()
    convo.send_message(user_message)
    answer=convo.last.text
    return answer
    

def chat(request):
    if request.method == 'POST':
        # Parse the JSON content from the request body
        data = json.loads(request.body.decode('utf-8'))
       
        # Access the 'user_input' key from the JSON data
        user_message = data.get('message', '')
       
        # Now you can use user_message in your logic
        print("User Message:", user_message)
       
        #Get bot response based on user input
        bot_response = get_bot_response1(user_message)

        # Save user message to the database
        ChatMessage.objects.create(user='User', message=user_message)
        # Save bot response to the database
        ChatMessage.objects.create(user='bot', message=bot_response)
        #bot_response=""
        return JsonResponse({'response': bot_response})
   
    messages = ChatMessage.objects.all()
    return render(request, 'chat.html', {'messages': messages})

def dashboard(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    return render(request,'dashboard.html')

def text_decryption(request):
    if not request.session.has_key('em'):
        return redirect ('/signin')
    if request.method=="POST":
        en_text=request.POST.get('text')
        dec_key=request.POST.get('key')
        decrypted_text = ''
        key_length = len(dec_key)
        for i, char in enumerate(en_text):
            if char.isalpha():
                key_index = i % key_length
                shift = ord(dec_key[key_index].upper()) - ord('A')
                if char.islower():
                    decrypted_char = chr((ord(char) - shift - ord('a')) % 26 + ord('a'))
                elif char.isupper():
                    decrypted_char = chr((ord(char) - shift - ord('A')) % 26 + ord('A'))
                decrypted_text += decrypted_char
            else:
                decrypted_text += char
        return render(request,'text_decryption_res.html',{'en_text':en_text,'dec_text':decrypted_text})
    else:
         return render(request,'text_decryption.html')

def text_decryption_res(request):
    return(request,'text_decryption_res.html')

def quickscan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    current_datetime = datetime.datetime.now()
    formatted_datetime = current_datetime.strftime('%Y-%m-%d %H:%M:%S')
    if request.method=="POST":
        import socket
        target=request.POST.get('target')
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
        # getting the ip address using gethostbyname
        # function
        t_IP = socket.gethostbyname(target)
        print("Starting scan on host: ", t_IP)
        port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        result=[]
        for i in port:
            l=[]
            try:
                s.connect((t_IP, i))
                l.append(i,'port open')
            except:
                l.append([i,'port Closed'])
            result.append(l)
        return render(request,'quickscanresult.html',{'results':result,'target':target,'dt':formatted_datetime})
    else:
        port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        return render(request,'quickscan.html',{'port':port})

def quickscanresult(request):
    return render(request,'quickscanresult.html')


def rangescan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=="POST":
        import socket
        start_code=int(request.POST.get('st'))
        end_code=int(request.POST.get('et'))
        target=request.POST.get('target')
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
        # getting the ip address using gethostbyname
        # function
        t_IP = socket.gethostbyname(target)
        print("Starting scan on host: ", t_IP)
        #port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        result=[]
        for i in range(start_code,end_code+1):
            print("Starting scan on host: ", t_IP,"on port",i)
            l=[]
            try:
                s.connect((t_IP, i))
                l.append(i,'port open')
            
            
            except:
                l.append([i,'port Closed'])
            result.append(l)
        return render(request,'rangescanresult.html',{'results':result,'target':target})
    else:
        return render(request,'rangescan.html')

def rangescanresult(request):
    return render(request,'rangescanresult.html')

def particularscan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=="POST":
        import socket
        port_no=int(request.POST.get('prt'))
        target=request.POST.get('target')
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
        # getting the ip address using gethostbyname
        # function
        t_IP = socket.gethostbyname(target)
        print("Starting scan on host: ", t_IP)
        #port=[20,21,23,25,53,443,110,135,137,138,139,1433,1434]
        result=[]
        print("Starting scan on host: ", t_IP,"on port",port_no)
        l=[]
        try:
            s.connect((t_IP, port_no))
            l.append(port_no,'port open')
        except:
            l.append([port_no,'port Closed'])
        result.append(l)
        return render(request,'particularscan.html',{'results':result,'target':target})
    else:
        return render(request,'particularscan.html')
    


import socket

def bannergrab(request):
    if not request.session.has_key('em'):
        return redirect ('/signin')
    if request.method == 'POST':
        target_host = request.POST.get('target_h')
        try:
            # Set the timeout value (in seconds)
            timeout = 10  # for example, set it to 10 seconds
            # Create a socket with a timeout
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout)

            # Attempt to convert the target host to an IP address
            socket.inet_aton(target_host)
        except socket.error:
            # If the IP address is not valid or there's a timeout, return an error response
            return render(request, 'doesnotexist.html', {'n': "Failed to retrieve information about the domain.", 't': target_host})
        # Define the target host and port
        # Perform banner grabbing for technology detection
        p = banner_grabbing(target_host)
        if p:
            return render(request, 'bgrabresult.html', {'target': target_host, 'p': p})
        else:
            return render(request,'bannergrab.html',{'msg':"We did not find any banners in the cache. Try a different target or use port scanner against the target range (as long as you have the authority)."})
    else:
        return render(request,'bannergrab.html')

def banner_grabbing(target_host):
    l = []
    client_socket = None  # Define client_socket with a default value
    try:
        target_port = 80
        print("target_host", target_host)
        # Create a socket object
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("client_socket")
        # Set a timeout for the connection
        client_socket.settimeout(400)
        print("timeout")
        # Connect to the target host and port
        client_socket.connect((target_host, target_port))
        print("socketconnect")
        # Send a request to the target service
        client_socket.send(b'GET / HTTP/1.1\r\nHost: ' + target_host.encode() + b'\r\n\r\n')

        # Receive the banner response
        banner = client_socket.recv(4096)

        # Decode the response
        banner_str = banner.decode()

        # Split the response into lines
        banner_lines = banner_str.split('\n')
        print("banner lines")
        # Extract specific headers for technology detection
        server_header = next((line for line in banner_lines if line.lower().startswith('server')), None)
        x_powered_by_header = next((line for line in banner_lines if line.lower().startswith('x-powered-by')), None)
        other_headers = [line for line in banner_lines if ':' in line and line.lower() not in [server_header, x_powered_by_header]]
        # Print the extracted headers
        print("[+] Technology detected for {}:{}".format(target_host, target_port))
        l.append("[+] Technology detected for {}:{}".format(target_host, target_port))
        if server_header:
            print("Server: {}".format(server_header.strip()))
            l.append("Server: {}".format(server_header.strip()))
        if x_powered_by_header:
            print("X-Powered-By: {}".format(x_powered_by_header.strip()))
            l.append("X-Powered-By: {}".format(x_powered_by_header.strip()))
        if other_headers:
            print("Other Headers:")
            for header in other_headers:
                print(header.strip())
                l.append(header.strip())

    except Exception as e:
        print("[-] Error: {}".format(e))

    finally:
        # Close the socket connection
        if client_socket:
            client_socket.close()
        return l


def bgrabresult(request):
    return render(request,'bgrabresult.html')

import base64  
import json
import requests
from django.http import HttpResponseServerError
import datetime
import whois
def whoisscan(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=='POST':
        n=request.POST.get('domain')
        url = "https://www.virustotal.com/api/v3/domains/"+str(n)

        headers = {
            "accept": "application/json",
            "x-apikey": "fb73b84c39d71e84c4c3bdae5a22d492b64d408bf4904715dfde755d3e29a23d"
            }
        import requests
        response = requests.request("GET",url, headers=headers)
        if response.status_code == 200:
            try:
                import requests
                import whois
                url = "https://www.virustotal.com/api/v3/ip_addresses/192.158.1.38"
                headers = {
                    "accept": "application/json",
                    "x-apikey": "1c3baef530189e1219c56d86ae48a5737def79b97b27972a2b54c2b90c8e3627"
                }
                n=request.POST.get('domain')
                w = whois.whois(n)
                if w.expiration_date:
                    date=w.expiration_date
                    first_date= date[0]
                    print(date)
                    print(first_date)
                else:
                    date="Not Known"
                # dates converted to datetime object
                k=w.text 
                k = [line for line in k.split('\n') if line.strip()]
                res=w
                return render(request,'whoisscanresult.html',{'l':k,'name':n,'result':res,'date':first_date})
            except whois.parser.PywhoisError as e:
                return render(request,'recordnotavailable.html',{'name':n})
        elif response.status_code == 404:
            # URL not found in VirusTotal database
            return render(request,'domain_unsafe.html',{'n':n})
        else:
            # Handle other status codes if needed
            error_message = "Error: Failed to retrieve domain information.<br>Enter correct domain details."
            formatted_error_message = f"<h1><center>{error_message}</center></h1>"
            return HttpResponseServerError(formatted_error_message)
    else:
        return render(request,'whoisscan.html')    
    

def text_encrypt(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method=="POST":
        text=request.POST.get('text')
        key=request.POST.get('key')
        ema=request.POST.get('ema')
        encrypted_text = ''
        key_length = len(key)
        for i, char in enumerate(text):
            if char.isalpha():
                key_index = i % key_length
                shift = ord(key[key_index].upper()) - ord('A')
                if char.islower():
                    encrypted_char = chr((ord(char) + shift - ord('a')) % 26 + ord('a'))
                elif char.isupper():
                    encrypted_char = chr((ord(char) + shift - ord('A')) % 26 + ord('A'))
                encrypted_text += encrypted_char
            else:
                encrypted_text += char
        subject="Encryption Key"
        message="Welcome! Your encryption key is "+key
        email_from=settings.EMAIL_HOST_USER
        recipient_list=[ema]
        send_mail(subject,message,email_from,recipient_list)
        return render(request,'text_encryption_res.html',{'en_text':encrypted_text,'og_text':text})
    else:
         return render(request,'text_encryption.html')
 
def text_encryption_res(request):
     if not request.session.has_key('em'):
        return redirect('/signin')
     if request.method=="POST":
          en_text=request.POST.get('en_text')
          return render(request,'text_decryption.html',{'en_text':en_text})
     else:
          return render(request,'text_encryption_res.html')    
     

def securitynews(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    s=news.get_news("security")
    return render(request,'securitynews.html',{'s':s})

def malwarenews(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    n=news.get_news("malware")
    return render(request,'malwarenews.html',{'m':n})

def databreach(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    s=news.get_news("dataBreach")
    return render(request,'databreach.html',{'s':s})


def cyberattack(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    from cybernews.cybernews import CyberNews
    news = CyberNews() # Instance is created
    s=news.get_news("cyberAttack")
    return render(request,'cyberattack.html',{'s':s})     


def verifyotp(request):
    if request.method=='POST':
        n=request.POST.get('nm')
        print("name")
        e=request.POST.get('em')
        print("email")
        p=request.POST.get('pw')
        print(p)
        en=request.POST.get('enter_ot')
        print(en)
        orr=request.POST.get('or_ot')
        print(orr)
        if en == orr:
            if user_register.objects.filter(email=e).exists():
                print("mai chal rha hu email exist vala")
                return render(request,'signin.html',{'msg':1})
            else:
                x=user_register()
                x.name=n
                x.email=e
                x.password=p
                x.confirmpassword=p
                x.save()
                msg="User successfully register"
                return render(request,'signin.html',{'msg':msg})
        else:
            msg="OTP does not match"
            return render(request,'signin.html',{'msg':msg})
    else:
        return render(request,'verifyotp.html')
    

def signup(request):
    if request.method=="POST":
        n=request.POST.get('nm')
        ema=request.POST.get('em')
        pas=request.POST.get('pw')
        cpas=request.POST.get('cpw')
        if user_register.objects.filter(email=ema).exists():
            return render(request,'signin.html',{'msg':1})
        else:
            if pas==cpas:
                s1="1234567890"
                res=random.sample(s1,6)
                otp=""
                for i in res:
                    otp+=i
                print(otp)
                subject="OTP"
                message="Your OTP for CyberShield Registration is "+otp+". Please do not share the OTP with anyone to keep yourself safe."
                email_from=settings.EMAIL_HOST_USER
                recipient_list=[ema]
                send_mail(subject,message,email_from,recipient_list)
                res="OTP generated successfully"
                # user=user_register()
                # user.name=n
                # user.email=ema
                # user.password=pas
                # user.confirmpassword=pas
                # user.save()
                # return redirect('/signin')
                return render(request,'verifyotp.html',{"n":n,"otp":otp,"e":ema,"p":pas})
            else:
                msg="password and confirm password doesnt match"
                return render(request,'signin.html',{'msg':3})
    else:
        return render(request,'signin.html')


import pandas as pd
from urllib.parse import urlparse
from django.conf import settings

def phishinglist(request):
    if not request.session.has_key('em'):
        return redirect('/signin')
    if request.method == 'POST':
        def extract_website(link):
            parsed_url = urlparse(link)
            if parsed_url.netloc:
                return parsed_url.netloc
            else:
                return parsed_url.path.split('/')[0]

        link = request.POST.get('target') 
        website = extract_website(link)
        print(website)  # Output: www.example.com
        result = 'Not Phishing'
              
        current_directory = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(current_directory, 'static/images/phishing_site_urls.csv.zip')
        print("File path:", file_path)

        try:
            df = pd.read_csv(file_path)
            dff = df['URL']
            df.columns = df.iloc[0, :]
            df = df.iloc[1:, :]
            for x in dff:
                if website in x:
                    result = 'Phishing website'
                    break
            print("Result", result)
            return render(request, 'phishinglist.html', {'result': result, 'target': link})
        except FileNotFoundError:
            print("File not found error")
            return render(request, 'phishinglist.html', {'result': 'Error: File not found', 'target': link})
    else:
        return render(request,'phishinglist.html')

