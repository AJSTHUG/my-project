import os
import jieba
import difflib

from homework.models import HomeworkSubmission
from similarity.models import SimilarityRecord

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from docx import Document

print("🔥 check_similarity 已加载:", os.path.abspath(__file__))


# ================================
# 读取 Word 文档内容
# ================================
def read_docx(file):
    document = Document(file)
    text = ""
    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"
    return text


# ================================
# 中文分词
# ================================
def chinese_tokenizer(text):
    return list(jieba.cut(text))


# ================================
# 文本相似度计算
# ================================
def calculate_similarity(text1, text2):
    vectorizer = TfidfVectorizer(tokenizer=chinese_tokenizer)
    tfidf_matrix = vectorizer.fit_transform([text1, text2])
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return similarity_matrix[0][0]


# ================================
# 相似内容提取
# ================================
def get_similar_content(text1, text2):
    s = difflib.SequenceMatcher(None, text1, text2)
    blocks = s.get_matching_blocks()

    result = []
    for block in blocks:
        if block.size > 20:
            same = text1[block.a:block.a + block.size]
            result.append(same.strip())

    return "\n\n".join(result[:5]) if result else "未检测到明显重复内容"


# ================================
# ⭐ 查重主函数（最终稳定版）
# ================================
def check_homework_similarity(homework_id):

    print("🔥🔥🔥 进入查重函数")

    submissions = list(
        HomeworkSubmission.objects.filter(homework_id=homework_id)
    )

    print("📊 提交数量:", len(submissions))

    if len(submissions) < 2:
        print("⚠️ 不足两份，不查重")
        return

    # 清空旧数据（防止重复）
    SimilarityRecord.objects.filter(
        submission1__homework_id=homework_id
    ).delete()

    print("🧹 已清空旧记录")

    # 两两比较
    for i in range(len(submissions)):
        for j in range(i + 1, len(submissions)):

            s1 = submissions[i]
            s2 = submissions[j]

            print(f"🔍 比较: {s1.id} vs {s2.id}")

            try:
                ext1 = os.path.splitext(s1.file.name)[1].lower()
                ext2 = os.path.splitext(s2.file.name)[1].lower()

                # 读取文件
                if ext1 == ".docx":
                    text1 = read_docx(s1.file)
                else:
                    with s1.file.open('rb') as f1:
                        text1 = f1.read().decode("utf-8", errors="ignore")

                if ext2 == ".docx":
                    text2 = read_docx(s2.file)
                else:
                    with s2.file.open('rb') as f2:
                        text2 = f2.read().decode("utf-8", errors="ignore")

                # 判断代码 or 文本
                code_ext = [".py", ".java", ".c", ".cpp"]

                if ext1 in code_ext and ext2 in code_ext:
                    print("💻 代码查重")
                    from similarity.code_similarity import calculate_code_similarity
                    similarity = calculate_code_similarity(text1, text2)
                else:
                    print("📄 文本查重")
                    similarity = calculate_similarity(text1, text2)

                print("👉 相似度:", similarity)

                # 相似内容
                same_content = get_similar_content(text1, text2)

                # ⭐ 保存数据库（关键）
                obj = SimilarityRecord.objects.create(
                    submission1=s1,
                    submission2=s2,
                    similarity=similarity,
                    same_content=same_content
                )

                print("✅ 写入成功 ID:", obj.id)

            except Exception as e:
                print("❌ 查重错误:", e)

    print("📊 最终记录数:", SimilarityRecord.objects.count())