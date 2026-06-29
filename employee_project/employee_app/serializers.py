from rest_framework import serializers
from .models import Employee

class EmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['employee_code', 'first_name', 'last_name', 'email',
                  'phone_number', 'department', 'designation',
                  'salary', 'joining_date', 'is_active']

    def validate_employee_code(self, value):
        if self.instance:
            return value
        if Employee.objects.filter(employee_code=value).exists():
            raise serializers.ValidationError("Employee code already exists.")
        return value
    def validate_email(self, value):
        if Employee.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value
    def validate_phone_number(self, value):
        if len(value) != 10:
            raise serializers.ValidationError("Phone number must be contain 10 digits.")
        return value
    def validate_salary(self, value):
        if value < 0:
            raise serializers.ValidationError("salary must be grater than 0.")
        return value