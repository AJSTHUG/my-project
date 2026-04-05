"""
Django settings for backend project.
"""

from pathlib import Path

# ===============================
# 基础路径
# ===============================
BASE_DIR = Path(__file__).resolve().parent.parent


# ===============================
# 安全配置
# ===============================
SECRET_KEY = "django-insecure-yniumo0k8)bnq%@sbt47^t1c%-r-j1b-!shz+x_j*840m5e$fs"

DEBUG = True

ALLOWED_HOSTS = []


# ===============================
# 应用注册
# ===============================
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # ⭐ 你的模块
    "users",
    "courses",
    "homework",
    "similarity",

    # ⭐ 跨域（必须）
    "corsheaders",
]


# ===============================
# 中间件
# ===============================
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",   # ⭐ 必须放第一
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# ===============================
# 路由
# ===============================
ROOT_URLCONF = "backend.urls"


# ===============================
# 模板配置
# ===============================
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",

        # ⭐ 支持全局 templates 目录
        "DIRS": [BASE_DIR / "templates"],

        "APP_DIRS": True,

        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# ===============================
# WSGI
# ===============================
WSGI_APPLICATION = "backend.wsgi.application"


# ===============================
# 数据库（MySQL）
# ===============================
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "homework_system",
        "USER": "root",
        "PASSWORD": "123456",
        "HOST": "127.0.0.1",
        "PORT": "3306",
        "OPTIONS": {
            "charset": "utf8mb4",
        },
    }
}


# ===============================
# 密码验证
# ===============================
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# ===============================
# 🌏 国际化
# ===============================
LANGUAGE_CODE = "zh-hans"

TIME_ZONE = "Asia/Shanghai"

USE_I18N = True
USE_TZ = False   # 避免时间错乱


# ===============================
# 静态文件
# ===============================
STATIC_URL = "static/"

STATICFILES_DIRS = [
    BASE_DIR / "static"
]


# ===============================
# 主键类型
# ===============================
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# ===============================
# 用户模型
# ===============================
AUTH_USER_MODEL = "users.User"


# ===============================
# ⭐⭐⭐ 跨域核心配置（Vue必须）
# ===============================
CORS_ALLOW_ALL_ORIGINS = True

# ⭐ 允许携带 cookie（非常关键）
CORS_ALLOW_CREDENTIALS = True

# ⭐ 允许所有头（防止被拦）
CORS_ALLOW_HEADERS = ["*"]