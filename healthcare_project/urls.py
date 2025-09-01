from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def project_home(request):
    return HttpResponse("""
        <h1>Healthcare Project</h1>
        <p>Welcome to the Healthcare Management System API.</p>
        <h2>Available Routes:</h2>
        <ul>
            
            <li><strong>/api/</strong> → API Endpoints (patients, doctors, etc.)</li>
                        <li><strong>/admin/</strong> → Django Admin Dashboard</li>
        </ul>
    """)

urlpatterns = [
    path('', project_home, name='project_home'),   # 👈 New root route
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]
