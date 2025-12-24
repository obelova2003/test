import re
from rest_framework import serializers


class PhoneNumberSerializer(serializers.Serializer):
    phone_number = serializers.CharField()

    def validate_phone_number(self, value):
        digits = re.sub(r"\D", "", value)

        if len(digits) == 10 and digits.startswith("9"):
            digits = "7" + digits
        elif len(digits) == 11 and digits.startswith(("8", "7")):
            digits = "7" + digits[1:]
        else:
            raise serializers.ValidationError("Некорректный формат номера")
        if len(digits) != 11 or not digits.startswith("79"):
            raise serializers.ValidationError("Номер не является российским мобильным")

        return f"+{digits}"