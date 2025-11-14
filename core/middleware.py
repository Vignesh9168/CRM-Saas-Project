from django.utils.deprecation import MiddlewareMixin 

from .models import Company 
from datetime import datetime
#abbs
class CurrentCompanyMiddleware(MiddlewareMixin):
    def process_request(self,request):
        request.company = None 
        #in urls, =/employees/?company=stanics-labs
        slug = request.GET.get("company")
        if slug:
            try:
                request.company =Company.objects.get(slug = slug)
            except Company.DoesNotExist:  #it prevents Django from crashing with an error.
                request.company = None 
        elif request.user.is_authenticated and request.user.active_company: #This is the fallback condition (only runs if no slug is found).
            request.company = request.user.active_company 



#I have created FEATURED one branch from dev branch


print(1+3)





















# class CurrentCompanyMiddleware(MiddlewareMixin):
#     """
#     DEMO MODE — Prints how middleware sets request.company
#     """

#     def process_request(self, request):
#         request.company = None
#         slug = request.GET.get("company")
#         print("\n⚙️  [Middleware Triggered]")
#         print(f"   Time: {datetime.now().strftime('%H:%M:%S')}")
#         print(f"   User Authenticated: {request.user.is_authenticated}")
#         print(f"   URL: {request.path}?{request.META.get('QUERY_STRING', '')}")


#         if slug:
#             try:
#                 company = Company.objects.get(slug=slug)
#                 request.company = company
#                 print(f"   ✅ Found via URL slug → {company.name}")
#             except Company.DoesNotExist:
#                 request.company = None
#                 print(f"   ❌ No company found for slug: {slug}")

#         elif request.user.is_authenticated and request.user.active_company:
#             request.company = request.user.active_company
#             print(f"   🔄 Using user's active_company → {request.company.name}")

#         else:
#             print("   ⚠️  No company context (anonymous user or no active company)")

#         print("⚙️  [Middleware Finished]\n")









































