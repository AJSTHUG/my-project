from django.contrib import admin
from .models import SimilarityRecord
from homework.models import HomeworkSubmission
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from django.http import HttpResponseRedirect
from docx import Document
import io


class SimilarityRecordAdmin(admin.ModelAdmin):
    list_display = ('submission1', 'submission2', 'similarity')
    actions = ['check_all_plagiarism']

    def check_all_plagiarism(self, request, queryset):
        subs = HomeworkSubmission.objects.all()

        def get_content(sub):
            sub.file.seek(0)
            try:
                if sub.file.name.endswith('.docx'):
                    doc = Document(io.BytesIO(sub.file.read()))
                    return "\n".join([p.text for p in doc.paragraphs])
                else:
                    return sub.file.read().decode('utf-8', 'ignore')
            except:
                return ""

        for i in range(len(subs)):
            for j in range(i + 1, len(subs)):
                sub1 = subs[i]
                sub2 = subs[j]

                if sub1.homework.id != sub2.homework.id:
                    continue

                c1 = get_content(sub1)
                c2 = get_content(sub2)

                if c1.strip() and c2.strip():
                    vec = TfidfVectorizer(analyzer='char', ngram_range=(1, 2))
                    tfidf = vec.fit_transform([c1, c2])
                    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]

                    if score >= 0.3:
                        SimilarityRecord.objects.get_or_create(
                            submission1=sub1,
                            submission2=sub2,
                            defaults={"similarity": round(score, 2)}
                        )

        self.message_user(request, "✅ 查重完成！")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

    check_all_plagiarism.short_description = "🔥 一键查重"


admin.site.register(SimilarityRecord, SimilarityRecordAdmin)