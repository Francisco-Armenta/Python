import json
from django.http import JsonResponse
def signIn(request):
  body = json.loads(request.body)
  email = body['email']
  password = body['password']

  if not email or not password:
    return JsonResponse({'success': False, 'error': 'Email and password are required'})

  
  return JsonResponse({'success': True})