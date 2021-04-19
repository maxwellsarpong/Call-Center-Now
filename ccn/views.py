from django.shortcuts import render, redirect
from .models import Products,Users,ComplainsSuggestions,Claim,Payments,Agents,AuthUser,OnlineLogins,Otp
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth.models import auth
from django.contrib import messages
import math, random
import requests
import base64
import datetime
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required





# Create your views here.
# index view of call center now
def index(request):
    return render(request, 'ccn/index.html')

# verification form view of call center now
@login_required
def verify_form(request):
    return render(request, 'ccn/verify.html')

# dashboard view of the crm software
@login_required
def home(request):
    return render(request, 'ccn/home.html')


# package view of the crm software
@login_required
def package(request):
    C = Products.objects.all()
    data = Products.objects.all()
    page = request.GET.get('page', 1)

    paginator = Paginator(data, 10)
    try:
        users = paginator.page(page)
    except PageNotAnInteger:
        users = paginator.page(1)
    except EmptyPage:
        users = paginator.page(paginator.num_pages)
    context = {'C':C, 'users':users}
    return render(request, 'ccn/package.html', context)


# customers view of the crm software
@login_required
def customers(request):
    customers = Users.objects.all()
    data = Users.objects.all()
    page = request.GET.get('page', 1)

    paginator = Paginator(data, 10)
    try:
        users = paginator.page(page)
    except PageNotAnInteger:
        users = paginator.page(1)
    except EmptyPage:
        users = paginator.page(paginator.num_pages)
    
    context = {'customers':customers, 'users':users}
    return render(request, 'ccn/customers.html', context)



# complains and suggestions view of the crm software
@login_required
def suggest(request):
    suggest = ComplainsSuggestions.objects.all()
    data = ComplainsSuggestions.objects.all()
    page = request.GET.get('page', 1)

    paginator = Paginator(data, 10)
    try:
        users = paginator.page(page)
    except PageNotAnInteger:
        users = paginator.page(1)
    except EmptyPage:
        users = paginator.page(paginator.num_pages)
    
    context = {'suggest':suggest, 'users':users}
    return render(request, 'ccn/comsugg.html', context)


# payments view of the crm software
@login_required
def payment(request):
    payment = Payments.objects.all()
    data = Payments.objects.all()
    page = request.GET.get('page', 1)

    paginator = Paginator(data, 10)
    try:
        users = paginator.page(page)
    except PageNotAnInteger:
        users = paginator.page(1)
    except EmptyPage:
        users = paginator.page(paginator.num_pages)
    
    context = {'payment':payment, 'users':users}
    return render(request, 'ccn/payment.html', context)



# method for the login
def login(request):
    if request.method =='POST':
        username = request.POST['username']
        password = request.POST['password']
        mobile_no = request.POST['mobile_no']
        
        #authenticating user
        user = auth.authenticate(username=username, password=password)
        phone = OnlineLogins.objects.filter(mobile_no = mobile_no).exists()
        # end of the authentication
        current_user = 0
        n = 0
        n += random. randint(0,22)
        # getting the current user id
        if request.user.is_authenticated:
            current_user += n
        # end of getting the current user

        

        if user and phone:

            # start of the otp code generation
            digits = "0123456789"
            generatedOTP = ""
            for i in range(4) :
                generatedOTP += digits[math.floor(random.random() * 10)]
            #end of otp code genration

            #generating datetime
            dt = datetime.datetime.now()
            #end of datetime

            # saving the OTP code into the database
            myOTP = Otp(code=generatedOTP, user_id=current_user, verified = 1, created_at = dt)
            myOTP.save()
            # end of OTP saving

            # sending sms to the phone number
            apiKey = 'cee3c15d-9b2f-4bb9-aa8b-3fa74d5eb334'
            apiSecret = 'aKH+J9KaoOvHK1KGvaEvcmbyYpFQjE3y'
            accountApiCredentials = f'{apiKey}:{apiSecret}'

            authToken = ''

            accountApiCredentialBytes = accountApiCredentials.encode('ascii')
            base64CredentialBytess = base64.b64encode(accountApiCredentialBytes)
            base64Credentials = base64CredentialBytess.decode('ascii')

            try:    
                sendResponse = requests.get("https://rest.smsportal.com/authentication", headers={'Authorization': f'Basic {base64Credentials}'})

                if sendResponse.status_code == 200:
                    jsonResponse = sendResponse.json()

                    authToken = jsonResponse['token']
                    
                    print(jsonResponse)
                else:
                    print(sendResponse.json())
            except Exception as e:
                print(e)

            if authToken != '':

                sendRequest = {
                "messages": [ {"content": f"{generatedOTP}", "destination": f">>>{mobile_no}<<<"} ]
                }

                try:
                    
                    sendResponse = requests.post("https://rest.smsportal.com/bulkmessages",
                    headers={'Authorization': f'Bearer {authToken}'},
                    json=sendRequest)
                    
                    if sendResponse.status_code == 200:
                        data = sendResponse.json()
                        data["sample"]
                        #print(data['sample'])
                    else:
                        print(sendResponse.json())
                except Exception as e:
                    print(e)
                    #end of the sms sending

            auth.login(request, user)
            return redirect('verify_form')
        else:
            messages.info(request, 'Invalid username or phone')
            return redirect('index')
    else:   
        return redirect('/') 

        
# OTP confirmation view
def SMS(request):
    if request.method == 'POST':
        code = request.POST['code']
        verification = Otp.objects.filter(code = code).exists()
        
        if verification:
            return redirect('home')
        else:
            messages.info(request, 'Invalid OTP code')
            return redirect('verify_form')

    else:
        return redirect('verify_form')



# log out view
def Quit(request):
    auth.logout(request)
    return redirect('/')

#method for generating the random otp
'''
def generateOtp():
    digits = "0123456789"
    OTP = ""
    for i in range(4) :
        OTP += digits[math.floor(random.random() * 10)]
  
    return OTP
'''

#method for sending the otp
'''
def send_sms():
    code = generateOtp()
    apiKey = 'cee3c15d-9b2f-4bb9-aa8b-3fa74d5eb334'
    apiSecret = 'aKH+J9KaoOvHK1KGvaEvcmbyYpFQjE3y'
    accountApiCredentials = f'{apiKey}:{apiSecret}'

    authToken = ''

    accountApiCredentialBytes = accountApiCredentials.encode('ascii')
    base64CredentialBytess = base64.b64encode(accountApiCredentialBytes)
    base64Credentials = base64CredentialBytess.decode('ascii')

    try:    
        sendResponse = requests.get("https://rest.smsportal.com/authentication", headers={'Authorization': f'Basic {base64Credentials}'})

        if sendResponse.status_code == 200:
            jsonResponse = sendResponse.json()

            authToken = jsonResponse['token']
            
            print(jsonResponse)
        else:
            print(sendResponse.json())
    except Exception as e:
        print(e)

    if authToken != '':

        sendRequest = {
           "messages": [ {"content": f"{code}", "destination": ">>>27847678400<<<"} ]
        }

        try:
            
            sendResponse = requests.post("https://rest.smsportal.com/bulkmessages",
            headers={'Authorization': f'Bearer {authToken}'},
            json=sendRequest)
             
            if sendResponse.status_code == 200:
                data = sendResponse.json()
                data["sample"]
                print(data['sample'])
            else:
                print(sendResponse.json())
        except Exception as e:
            print(e)

'''





