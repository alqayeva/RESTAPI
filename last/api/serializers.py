# from rest_framework import serializers
# from last.models import Text,Qazetci
# from datetime import datetime,date
# from django.utils.timesince import timesince
# from datetime import date




# # Easy serializers

    

# # Qazetci Serializer




# # Text Serializer (ModelSerializer style)

# # class TextSerial(serializers.ModelSerializer):
# #     time_since_pub = serializers.SerializerMethodField()
# #     yazici = QazetciSerial()  # Nested serializer for the writer

# #     class Meta:
# #         model = Text
# #         fields = '__all__'

# #     # Calculate time since publication
# #     def get_time_since_pub(self, obj):
# #         if obj.aktiv:
# #             now = datetime.now()
# #             pub_date = obj.yayim_tarixi
# #             return timesince(pub_date, now)
# #         return 'AKTIV DEYIL'

# #     # Field-level validation for publication date
# #     def validate_yayim_tarixi(self, value):
# #         today = date.today()
# #         if value > today:
# #             raise serializers.ValidationError("Yayim tarixi duzgun deyil")
# #         return value

# #     # Object-level validation (optional)
# #     def validate(self, data):
# #         if 'basliq' in data and 'aciqlama' in data:
# #             if data['basliq'] == data['aciqlama']:
# #                 raise serializers.ValidationError(
# #                     "Basliq ve aciqlama eyni ola bilmez. Basqa aciqlama girin."
# #                 )
# #         return data

# #     #Field-level validation for basliq
# #     def validate_basliq(self, value):
# #         if len(value) < 20:
# #             raise serializers.ValidationError(
# #                 f"Basliq alani minimum 20 character olmalidi. Siz {len(value)} character girdiniz."
# #             )
# #         return value



# # Standart serializers
# class TextSerial(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     yazici = serializers.CharField()
#     basliq = serializers.CharField()
#     aciqlama = serializers.CharField()
#     metn = serializers.CharField()
#     seher = serializers.CharField()
#     aktiv = serializers.BooleanField()
#     guncel_tarix = serializers.DateTimeField(read_only=True)



#     def create(self, validated_data):
#         return Text.objects.create(**validated_data)

#     def update(self, instance, validated_data):
#         instance.yazici = validated_data.get('yazici', instance.yazici)
#         instance.basliq = validated_data.get('basliq', instance.basliq)
#         instance.aciqlama = validated_data.get('aciqlama', instance.aciqlama)
#         instance.metn = validated_data.get('metn', instance.metn)
#         instance.seher = validated_data.get('seher', instance.seher)
#         instance.aktiv = validated_data.get('aktiv', instance.aktiv)
#         instance.save()
#         return instance
    
    
#     def validate(self,data):  #object level
#         if data['basliq']==data['aciqlama']:
#             raise serializers.ValidationError(
#                 'Basliq  ve aciqlama eyni ola bilmez.Basga aciqlama girin'
#             )
#         return data
    
#     def validate_basliq(self,value):
#         if len(value)<20:
#             raise serializers.ValidationError(f'Basliq alani min 20 chracters olmalidi.Siz {len(value)} chracters girin ')
#         return value


# class QazetciSerial(serializers.ModelSerializer):
#     class Meta:
#         model = Qazetci
#         fields = '__all__'






from rest_framework import serializers
from last.models import Text, Qazetci


class QazetciSerial(serializers.ModelSerializer):
    class Meta:
        model = Qazetci
        fields = '__all__'


class TextSerial(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)

    yazici = serializers.PrimaryKeyRelatedField(
        queryset=Qazetci.objects.all()
    )

    basliq = serializers.CharField()
    aciqlama = serializers.CharField()
    metn = serializers.CharField()
    seher = serializers.CharField()
    aktiv = serializers.BooleanField()
    guncel_tarix = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        return Text.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.yazici = validated_data.get('yazici', instance.yazici)
        instance.basliq = validated_data.get('basliq', instance.basliq)
        instance.aciqlama = validated_data.get('aciqlama', instance.aciqlama)
        instance.metn = validated_data.get('metn', instance.metn)
        instance.seher = validated_data.get('seher', instance.seher)
        instance.aktiv = validated_data.get('aktiv', instance.aktiv)
        instance.save()
        return instance

    def validate(self, data):
        if data['basliq'] == data['aciqlama']:
            raise serializers.ValidationError(
                "Basliq ve aciqlama eyni ola bilmez"
            )
        return data

    def validate_basliq(self, value):
        if len(value) < 20:
            raise serializers.ValidationError(
                f"Basliq minimum 20 character olmalidir. Siz {len(value)} yazdiniz."
            )
        return value