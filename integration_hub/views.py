from rest_framework.decorators import api_view
from rest_framework.response import Response
import requests

BASE_URL = "http://127.0.0.1:8000/api"

@api_view(['GET'])
def get_student_details(request, student_id):
    """Hub endpoint that consolidates data from all systems"""
    try:
        student_response = requests.get(f"{BASE_URL}/students/{student_id}/")
        if student_response.status_code == 404:
            return Response({"error": "Student not found"}, status=404)
        student_data = student_response.json()
        
        library_response = requests.get(f"{BASE_URL}/library/")
        library_data = library_response.json()
        
        payment_response = requests.get(f"{BASE_URL}/payments/")
        payment_data = payment_response.json()
        
        consolidated_data = {
            "student_info": student_data,
            "library_records": [record for record in library_data if record.get('student_id') == student_id],
            "payment_records": [payment for payment in payment_data if payment.get('student_id') == student_id]
        }
        return Response(consolidated_data)
        
    except Exception as e:
        return Response({"error": str(e)}, status=500)