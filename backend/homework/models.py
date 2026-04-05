from django.db import models
from users.models import User
import jieba
import jieba.analyse


class Homework(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class HomeworkSubmission(models.Model):
    homework = models.ForeignKey(Homework, on_delete=models.CASCADE)
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={"role": "student"}
    )
    file = models.FileField(upload_to='submissions/')

    # ⭐ 成绩功能
    score = models.FloatField(blank=True, null=True)
    comment = models.TextField(blank=True, null=True)  # ⭐ 新增评语

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.homework.title}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if not is_new:
            return

        print("🔥 开始自动查重")

        try:
            from similarity.models import SimilarityRecord
            from sklearn.feature_extraction.text import TfidfVectorizer
            from sklearn.metrics.pairwise import cosine_similarity
            from docx import Document
            import io

            def get_content(sub):
                sub.file.seek(0)
                try:
                    if sub.file.name.endswith('.docx'):
                        doc = Document(io.BytesIO(sub.file.read()))
                        return "\n".join([p.text for p in doc.paragraphs])
                    else:
                        return sub.file.read().decode('utf-8', errors='ignore')
                except Exception as e:
                    print("❌ 读取失败:", e)
                    return ""

            def clean_text(text):
                text = text.replace(" ", "").replace("\n", "").strip()
                return text

            def add_keywords(text):
                keywords = jieba.analyse.extract_tags(text, topK=5)
                for word in keywords:
                    text += (" " + word) * 2
                return text

            current_txt = add_keywords(clean_text(get_content(self)))

            others = HomeworkSubmission.objects.filter(
                homework=self.homework
            ).exclude(id=self.id)

            for other in others:
                other_txt = add_keywords(clean_text(get_content(other)))

                if current_txt and other_txt:
                    vec = TfidfVectorizer(
                        tokenizer=jieba.lcut,
                        stop_words=['的', '了', '和', '是'],
                        ngram_range=(1, 2)
                    )

                    tfidf = vec.fit_transform([current_txt, other_txt])

                    score = float(
                        cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
                    )

                    print("👉 相似度:", score)

                    if score >= 0.4:
                        SimilarityRecord.objects.get_or_create(
                            submission1=self if self.id < other.id else other,
                            submission2=other if self.id < other.id else self,
                            defaults={"similarity": round(score, 2)}
                        )

        except Exception as e:
            print("❌ 查重错误：", e)