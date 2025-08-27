from django.http import JsonResponse, HttpRequest
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth.hashers import check_password
from .models import UserModel
import json

@csrf_exempt              # 先临时关闭 CSRF 校验（生产建议用 token / JWT 代替）
@require_POST             # 限制只能用 POST 请求
def login_request(request: HttpRequest):
    try:
        data = json.loads(request.body.decode('utf-8'))  # 解析 JSON 请求体
        phone = data.get("phone")
        password = data.get("password")

        if not phone or not password:
            return JsonResponse({"code": 400, "msg": "手机号和密码不能为空"})

        # 查找用户
        try:
            user = UserModel.objects.get(phone=phone)
        except UserModel.DoesNotExist:
            return JsonResponse({"code": 404, "msg": "用户不存在"})

        # 假设你在 UserModel 里有一个 password 字段，并存储的是加密后的密码
        if not check_password(password, user.password):
            return JsonResponse({"code": 401, "msg": "密码错误"})

        # 登录成功
        return JsonResponse({
            "code": 200,
            "msg": "登录成功",
            "data": {
                "user_id": user.id,
                "nickname": user.nickname,
                "phone": user.phone,
                "gender": user.get_gender_display(),
                "icon": user.icon,
            }
        })

    except Exception as e:
        return JsonResponse({"code": 500, "msg": str(e)})
