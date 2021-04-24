from django.conf.urls import url
from .import views

urlpatterns = [
 url(r'^$', views.index, name='index'),
 url('verify-form', views.verify_form, name='verify_form'),
 url('home', views.home, name='home'),
 url('package', views.package, name='package'),
 url('customers', views.customers, name='customers'),
 url('suggest', views.suggest, name='suggest'),
 url('payment', views.payment, name='payment'),
 url('SMS', views.SMS, name='SMS'),
 url('login', views.login, name='login'),
 url('Quit', views.Quit, name='Quit'),
 url('Identity', views.Identity, name='Identity'),
 url('Receipt', views.Receipt, name='Receipt'),
 url('dependent', views.dependent, name='dependent'),
 url('measure', views.measure, name='mesaure'),
 url('report', views.report, name='report'),
 url('search', views.search, name='search'),
 url('cash', views.cash, name='cash'),
 url('person', views.person, name='person'),
 url('beneficiary', views.beneficiary, name='beneficiary'),
  url('gather', views.gather, name='gather'),
]