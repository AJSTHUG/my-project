from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from homework.models import Homework, HomeworkSubmission
from similarity.check_similarity import check_homework_similarity


# ===============================
# 提交作业
# ===============================
def submit_homework(request):
    if request.method == "POST":

        # ⭐ 防止未登录直接提交（关键）
        if not request.user.is_authenticated:
            return JsonResponse({
                "success": False,
                "msg": "未登录"
            })

        homework_id = request.POST.get("homework_id")
        file = request.FILES.get("file")

        HomeworkSubmission.objects.create(
            homework_id=homework_id,
            file=file,
            student=request.user   # ✅ 这里没问题
        )

        check_homework_similarity(homework_id)

        return JsonResponse({"success": True, "msg": "提交成功"})

    return JsonResponse({"success": False, "msg": "只支持POST请求"})


# ===============================
# 作业列表
# ===============================
def homework_list_api(request):
    data = []
    for h in Homework.objects.all():
        data.append({
            "id": h.id,
            "title": h.title
        })
    return JsonResponse({"data": data})


# ===============================
# ⭐ 提交状态（已修复🔥）
# ===============================
def submission_status_api(request):

    # ⭐⭐⭐ 核心修复：判断登录状态
    if not request.user.is_authenticated:
        return JsonResponse({
            "data": [],
            "msg": "未登录"
        })

    user = request.user

    result = []
    for hw in Homework.objects.all():
        submitted = HomeworkSubmission.objects.filter(
            homework=hw,
            student=user   # ✅ 现在不会再报错
        ).exists()

        result.append({
            "id": hw.id,
            "title": hw.title,
            "submitted": submitted
        })

    return JsonResponse({"data": result})


# ===============================
# 成绩图表
# ===============================
def score_chart_api(request, homework_id):
    homework = get_object_or_404(Homework, id=homework_id)

    submissions = HomeworkSubmission.objects.filter(homework_id=homework_id)

    data = []
    for s in submissions:
        data.append({
            "name": s.student.username,
            "score": float(s.score) if s.score else 0
        })

    return JsonResponse({
        "title": homework.title,
        "data": data
    })