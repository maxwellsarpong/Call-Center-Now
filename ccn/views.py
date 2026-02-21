from django.shortcuts import render, redirect
from .models import Products,Users,ComplainsSuggestions,Claim,Depends,Payments,Agents,AuthUser,OnlineLogins,Otp,Customers,SpeedinfoStorageDatabase,UserVisitUservisit
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth.models import auth
from django.contrib import messages
import math, random
import requests
import base64
import datetime
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from simple_search import search_filter







# Create your views here.
# index view of call center now
def index(request):
    return render(request, 'ccn/index.html')

# verification form view of call center now
#@login_required
def verify_form(request):
    return render(request, 'ccn/verify.html')

# dashboard view of the crm software
#@login_required
def home(request):
    #session count
    val = []
    aa = UserVisitUservisit.objects.values('session_key')[0]
    for k, v in aa.items():
        if v not in val:
            val.append(v)
    es = len(val)
    

    #getting user page views count
    page= []
    i = SpeedinfoStorageDatabase.objects.values('view_name')[0]
    print(i)
    for k, v in i.items():
        if v not in val:
            page.append(v)
    print(i)
    #cou = instance['view_name']
    desc = len(page)


    #getting total time data
    time = []
    t = SpeedinfoStorageDatabase.objects.values('total_time')[0] 
    print(t)

    #getting users count
    u = Customers.objects.all()
    num = len(u)
    rate = num/100

    #getting name of the day
    dt = datetime.datetime.now()
    d = dt.strftime("%A")
    context = {"dt":dt, "d":d, "num":num, "rate":rate, "desc":desc, "es":es}
    return render(request, 'ccn/home.html', context)


# package view of the crm software
@login_required
def package(request):
    C = Products.objects.all()
    context = {'C':C}
    return render(request, 'ccn/package.html', context)


# customers view of the crm software
@login_required
def customers(request):
    customers = Customers.objects.all()
    
    context = {'customers':customers}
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
    
    context = {'payment':payment}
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
            myOTP = Otp(code=generatedOTP, user_id=request.user.id, verified = 1, created_at = dt)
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
                sendResponse = requests.get(timeout=10, "https://rest.smsportal.com/authentication", headers={'Authorization': f'Basic {base64Credentials}'})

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
                    
                    sendResponse = requests.post(timeout=10, "https://rest.smsportal.com/bulkmessages",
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
            return redirect('customers')
        else:
            messages.info(request, 'Invalid OTP code')
            return redirect('verify_form')

    else:
        return redirect('verify_form')



# log out view
def Quit(request):
    auth.logout(request)
    return redirect('/')



# customer verification logic
def Identity(request):
    if request.method == 'POST':
        id_no = request.POST['id_no']
        phone = request.POST['phone']
        pol_no = request.POST['pol_no']
        #last = request.POST['last']


        c = Customers.objects.filter(idno=id_no, mobile=phone, cusno=pol_no).exists()

        if c:
            p = Customers.objects.filter(cusno= f'{pol_no}')
            messages.success(request, "Success. Exist in the database")
            return render(request,'ccn/customers.html', {"p":p})
        else:
            messages.warning(request, "Failed. Does not exist")
            return redirect('customers')



# payment verification form
@login_required
def Receipt(request):
    if request.method == 'POST':
        receiptno = request.POST['receiptno']

        value = Payments.objects.filter(receiptno = receiptno).exists()

        if value:
            p = Payments.objects.filter(receiptno= f'{receiptno}')
            messages.success(request, "success. Receipt verified")
            return render(request, 'ccn/payment.html', {"p":p})
        else:
            messages.warning(request, "Failed. Receipt does not exist")
            return render(request, 'ccn/payment.html')





# method for logging the complains and suggestions
@login_required
def measure(request):
    if request.method == 'POST':
        #comsus_id = request.POST['comsus_id']
        #created_on = request.POST['created_on']
        category = request.POST['category']
        comp_class = request.POST['comp_class']
        complain = request.POST['complain']
        related_to = request.POST['related_to']
        narration = request.POST['narration']
        #record = request.POST['record']

        created_on = datetime.datetime.now()
        #current_user = request.user

        Check = ComplainsSuggestions.objects.filter(category=category, compclass=comp_class, complainant=complain, relatedto=related_to, narration=narration, recordby=request.user.id).exists()

        if Check:
            messages.warning(request, "failed. complain or suggestion already exist")
            return redirect('suggest')

        else:
            c = ComplainsSuggestions(created_on = created_on, category=category, compclass=comp_class, complainant=complain, relatedto=related_to, narration=narration, recordby=request.user.id)
            c.save()
            messages.success(request, "Success. complain or suggestion added")
            return redirect('suggest')


# dependents view of the page
@login_required
def dependent(request):
    d = Depends.objects.all()
    context = {"d":d}
    return render(request, "ccn/dependent.html", context)



# reports views of the system
@login_required
def report(request):
    #u = UserVisitUservisit.objects.all()
    s = SpeedinfoStorageDatabase.objects.all()
    context = {"s":s}
    return render(request, "ccn/reports.html", context)



# products search button
def search(request):
    if request.method =='POST':
        value = request.POST['search']
        fields = ['stockcode','startage','endage','description','spouses','category','reinsurecode','price']
        word = Products.objects.filter(search_filter(fields, value.strip()))

        if word:
            return render(request, "ccn/package.html", {"word":word})
        else:
            messages.warning(request, "record does not exist")
            return redirect('package')



# payment search button
def cash(request):
    if request.method =='POST':
        value = request.POST['search']
        fields = ['receiptno','polno','entry','description','amount','narration','agent_no','user_id']
        p = Payments.objects.filter(search_filter(fields, value.strip()))

        if p:
            return render(request, "ccn/payment.html", {"p":p})
        else:
            messages.warning(request, "record does not exist")
            return render(request, 'ccn/payment.html')


# customers search button
def person(request):
    if request.method =='POST':
        value = request.POST['search']
        fields = ['cusno','othername','surname','gender','idtype','idno','birthdate','agejoined','mobile','telwork','email','address','status']
        p = Customers.objects.filter(search_filter(fields, value.strip()))

        if p:
            return render(request, "ccn/customers.html", {"p":p})
        else:
            messages.warning(request, "record does not exist")
            return render(request, 'ccn/customers.html')



# dependents search button
def beneficiary(request):
    if request.method =='POST':
        value = request.POST['search']
        fields = ['polno','fullname','idno','birthdate','relationship','idno','birthdate','age','relationship','entry']
        ben = Depends.objects.filter(search_filter(fields, value.strip()))

        if ben:
            return render(request, "ccn/dependent.html", {"ben":ben})
        else:
            messages.warning(request, "record does not exist")
            return render(request, 'ccn/dependent.html')



# complain or suggestion search button
def gather(request):
    if request.method =='POST':
        value = request.POST['search']
        fields = ['created_on','category','compclass','complainant','relatedto','narration','recordby']
        d = ComplainsSuggestions.objects.filter(search_filter(fields, value.strip()))

        if d:
            return render(request, "ccn/comsugg.html", {"d":d})
        else:
            messages.warning(request, "record does not exist")
            return render(request, 'ccn/comsugg.html')
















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
        sendResponse = requests.get(timeout=10, "https://rest.smsportal.com/authentication", headers={'Authorization': f'Basic {base64Credentials}'})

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
            
            sendResponse = requests.post(timeout=10, "https://rest.smsportal.com/bulkmessages",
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





