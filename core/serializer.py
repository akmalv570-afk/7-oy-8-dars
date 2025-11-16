from rest_framework import serializers
from .models import Student



# class EmployeeSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Employee
#         fields = "__all__"

#     is_senior = serializers.SerializerMethodField()


    
#     def get_is_senior(self,object):
#         return object.age>=40
    
#     def validate_age(self, value):
#         if  value < 20:
#             raise serializers.ValidationError('Hodim 20 yoshdan kichik bolishi mumkin emas')
#         return value


class StudentSerializer(serializers.ModelSerializer):
    
    grade = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = ['id','name','subject','score','grade']

    
    def get_grade(self,object):
        
        score = object.score

        if score >= 90:
            return "A"
    
        elif score >= 80:
            return "B"
    
        elif score >= 70:
            return "C"
    
        elif score >= 60:
            return "D"
        else:
            return "F"


    def validate_score(self, value):
        if value>100 or value<0:
            raise serializers.ValidationError("score 0 dan 100 gacha bolishi kerak!")
        return value
