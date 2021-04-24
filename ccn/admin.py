from django.contrib import admin
from .models import AuthUser,Agents,Payments,Products,Depends,AttachedDocs,Branchdecs,Branches,Customers,Business,CallCenter,Cash,Category,Claim,OnlineLogins,ComplainsSuggestions

# Register your models here.

admin.site.site_header = 'Call Center Now'
admin.site.site_title = 'Call Center Now'
admin.site.index_title = 'Call Center Now'
admin.site.register(AuthUser)
admin.site.register(Agents)
admin.site.register(AttachedDocs)
admin.site.register(Branchdecs)
admin.site.register(Branches)
admin.site.register(Business)
admin.site.register(CallCenter)
admin.site.register(Cash)
admin.site.register(Category)
admin.site.register(Claim)
admin.site.register(ComplainsSuggestions)
admin.site.register(OnlineLogins)
admin.site.register(Customers)
admin.site.register(Payments)
admin.site.register(Products)
admin.site.register(Depends)
