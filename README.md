
# Call Center Now

Call Center Now is a web application built with Django, Bootstrap Css, and Mysql Server. Call Center Now interacts with two kinds of users, that is the  call agent and the customer. Call Center Now  has two factor authentication for the agents.Call Agents logs in with their credentials, then an OTP code is sent to their phone via sms to verify their identity. After call agents logs in their task is to verify with the system customers transactions, identity, insurance policiies, payments codes of customers, etc. In a nutshell, CCN is to ease the work of call agents.


## INSTALLATION
```
cd CallCenterNow

pip install -r requirements.txt

python manage.py runserver
```


## API Reference

#### Get all items

```http
API for sending sms
  https://cp.smsportal.com/
```

```http
API for gathering metrics of agents activities over the system
  https://github.com/catcombo/django-speedinfo
```


```http
Api for gathering information about agents
https://pypi.org/project/django-user-visit/
```


  

    
