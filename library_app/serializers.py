from rest_framework import serializers
from .models import LibraryRecord

class LibraryRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = LibraryRecord
        fields = ['student_id', 'has_fines', 'amount_due']