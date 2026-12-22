from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):


    #this will not show the password in responses
    password = serializers.CharField(write_only=True)

    class Meta:
       model = User
       fields = [
            'id',
            'username',
            'email',
            'password',
            'first_name',
            'last_name',
        ]
    
    #overide the create function that hash password
    #normal create function simply 
    def create(self, validated_data) :
        user = User.objects.create_user(**validated_data)
        return user