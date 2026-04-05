import jieba
from django.shortcuts import render
from django.http import JsonResponse
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from similarity.models import SimilarityRecord


# ===============================
# 中文分词
# ===============================
def chinese_tokenizer(text):
    return jieba.lcut(text)


# ===============================
# 文本相似度计算
# ===============================
def calculate_similarity(text1, text2):
    documents = [text1, text2]

    vectorizer = TfidfVectorizer(tokenizer=chinese_tokenizer)
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return similarity[0][0]


# ===============================
# ⭐ 工具函数：自动识别ID类型
# ===============================
def get_real_homework_id(input_id):
    """
    如果传的是 submission_id，就转换成 homework_id
    如果本身就是 homework_id，就直接返回
    """
    try:
        from homework.models import HomeworkSubmission

        submission = HomeworkSubmission.objects.get(id=input_id)
        return submission.homework.id   # 转换
    except:
        return input_id   # 本身就是 homework_id


# ===============================
# JSON接口（用于前后端分离）
# ===============================
def similarity_report(request, homework_id):

    homework_id = get_real_homework_id(homework_id)  # ⭐ 自动修正

    records = SimilarityRecord.objects.filter(
        submission1__homework_id=homework_id
    ).order_by('-similarity')

    data = []

    for r in records:
        data.append({
            "学生1": r.submission1.student.username,
            "学生2": r.submission2.student.username,
            "相似度": round(r.similarity, 2),
            "记录ID": r.id
        })

    return JsonResponse(data, safe=False)


# ===============================
# 页面展示（列表页）
# ===============================
def similarity_report_page(request, homework_id):

    homework_id = get_real_homework_id(homework_id)  # ⭐ 自动修正

    records = SimilarityRecord.objects.filter(
        submission1__homework_id=homework_id
    ).order_by('-similarity')

    return render(request, "similarity/similarity_report.html", {
        "records": records,
        "homework_id": homework_id
    })


# ===============================
# 查重详情页（核心）
# ===============================
def similarity_detail(request, record_id):

    record = SimilarityRecord.objects.get(id=record_id)

    return render(request, "similarity/detail.html", {
        "r": record
    })


# ===============================
# 测试函数
# ===============================
def test_similarity():
    text1 = "机器学习是人工智能的重要组成部分"
    text2 = "人工智能的重要部分是机器学习"

    sim = calculate_similarity(text1, text2)
    print("相似度:", sim)