import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 去除代码注释
def remove_comments(code):

    # C / Java 注释
    code = re.sub(r"//.*", "", code)
    code = re.sub(r"/\*[\s\S]*?\*/", "", code)

    # Python 注释
    code = re.sub(r"#.*", "", code)

    return code


# 代码预处理
def preprocess_code(code):

    code = remove_comments(code)

    # 去掉多余空格
    code = re.sub(r"\s+", " ", code)

    return code


# 计算代码相似度
def calculate_code_similarity(code1, code2):

    code1 = preprocess_code(code1)
    code2 = preprocess_code(code2)

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform([code1, code2])

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return similarity[0][0]