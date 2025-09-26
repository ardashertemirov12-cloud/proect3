from rest_framework import serializers
from .models import Kitob,Yangiliklar, Sevimli_filmlar



class YangiliklarSerializers(serializers.ModelSerializer):
    class Meta:
        model = Yangiliklar
        fields = '__all__'


class KitobSerializers(serializers.ModelSerializer):
    class Meta:
        model = Kitob
        fields=  '__all__'


class Sevimli_filmlarSerializers(serializers.ModelSerializer):
    class Meta:
        model = Sevimli_filmlar
        fields = '__all__'
















