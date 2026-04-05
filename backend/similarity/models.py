from django.db import models
from homework.models import HomeworkSubmission


class SimilarityRecord(models.Model):

    submission1 = models.ForeignKey(
        HomeworkSubmission,
        on_delete=models.CASCADE,
        related_name='similarity_a'
    )

    submission2 = models.ForeignKey(
        HomeworkSubmission,
        on_delete=models.CASCADE,
        related_name='similarity_b'
    )

    similarity = models.FloatField()

    # ⭐ 相似内容（新增字段）
    same_content = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"相似度: {self.similarity:.2f} | {self.submission1.student.username} - {self.submission2.student.username}"

    class Meta:
        verbose_name = "查重记录"
        verbose_name_plural = "查重记录"