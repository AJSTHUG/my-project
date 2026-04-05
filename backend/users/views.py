from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


# ===============================
# 登录接口
# ===============================
@csrf_exempt
def login_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            username = data.get("username")
            password = data.get("password")

            user = authenticate(username=username, password=password)

            if user:
                login(request, user)

                return JsonResponse({
                    "success": True,
                    "message": "登录成功",
                    "username": user.username,
                    "role": user.role   # ⭐ 加上角色（后面用）
                })
            else:
                return JsonResponse({
                    "success": False,
                    "message": "用户名或密码错误"
                })

        except Exception as e:
            return JsonResponse({
                "success": False,
                "message": f"错误：{str(e)}"
            })

    return JsonResponse({
        "success": False,
        "message": "只支持 POST 请求"
    })


# ===============================
# 退出登录
# ===============================
@csrf_exempt
def logout_api(request):
    logout(request)
    return JsonResponse({
        "success": True,
        "message": "已登出"
    })