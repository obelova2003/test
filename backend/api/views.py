import re
import requests
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import PhoneNumber
from .serializers import PhoneNumberSerializer

class PhoneNumberView(APIView):
    queryset = PhoneNumber.objects.all()
    serializer_class = PhoneNumberSerializer

    def extract_all_codes(self, data):
        codes = []
        def recurse(items):
            for item in (items if isinstance(items, list) else [items]):
                if not isinstance(item, dict):
                    continue
                code = item.get("code", "")
                if re.fullmatch(r"[\d.]+", code):
                    codes.append((code, item.get("name", "")))
                recurse(item.get("items", []))
        recurse(data)
        return codes

    def find_best_okved_by_suffix(self, phone_digits: str, okved_list):
        best = None
        max_len = 0
        for code, name in okved_list:
            clean_code = code.replace(".", "")
            for n in range(min(len(phone_digits), len(clean_code)), 0, -1):
                if phone_digits.endswith(clean_code[-n:]):
                    if n > max_len:
                        max_len = n
                        best = (code, name, n)
                    break
        return best

    def post(self, request, *args, **kwargs):
        serializer = PhoneNumberSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"error": serializer.errors["phone_number"][0]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        normalized_phone = serializer.validated_data["phone_number"]
        phone_digits = normalized_phone[2:]

        okved_url = "https://raw.githubusercontent.com/bergstar/testcase/master/okved.json"
        try:
            response = requests.get(okved_url)
            okved_data = response.json()
        except Exception as e:
            return Response(
                {"error": f"Не удалось загрузить ОКВЭД json: {str(e)}"},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        okved_list = self.extract_all_codes(okved_data)
        if not okved_list:
            return Response(
                {"error": "Нет подходящего кода ОКВЭД"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

        match = self.find_best_okved_by_suffix(phone_digits, okved_list)

        okved_code, okved_name, match_length = match

        PhoneNumber.objects.create(phone_number=normalized_phone)

        return Response({
            "Номер телефона": normalized_phone,
            "Код ОКВЭД": okved_code,
            "Название ОКВЭД": okved_name,
            "Длина совпадения": match_length,
        }, status=status.HTTP_200_OK)