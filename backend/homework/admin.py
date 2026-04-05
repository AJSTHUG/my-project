from django.contrib import admin
from .models import Homework, HomeworkSubmission


@admin.register(Homework)
class HomeworkAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")


@admin.register(HomeworkSubmission)
class HomeworkSubmissionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "student",
        "homework",
        "score",
        "submitted_at"
    )

    list_editable = ("score",)  # ⭐ 可直接改分

    search_fields = ("student__username",)

    list_filter = ("homework",)

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

        print("🔥 后台触发查重")

        from similarity.check_similarity import check_homework_similarity
        check_homework_similarity(obj.homework.id)