#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os

# Telegram Bot Token
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")

# Quiz Configuration
SUBJECTS = ["Internet Technology", "Software Engineering", "Data Structures", "Computer Networks", "Database Systems"]
LECTURES_PER_SUBJECT = 14
QUESTIONS_PER_LECTURE = 10

# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUIZ_DATA_DIR = os.path.join(BASE_DIR, "quiz_data")
SESSIONS_DIR = os.path.join(BASE_DIR, "sessions")
QUESTIONS_DIR = os.path.join(QUIZ_DATA_DIR, "questions")
LEADERBOARD_FILE = os.path.join(QUIZ_DATA_DIR, "leaderboard.json")

# Egyptian Arabic humor responses
PERFECT_SCORE_RESPONSES = [
    "ما شاء الله عليك! 🚀 انت دلوقتي في المركز {position} على لوحة المتصدرين!",
    "برافو عليك! 💯 شغل عالي المستوى! انت دلوقتي في المركز {position}!",
    "عبقرية مصرية خالصة! 🧠 مركزك دلوقتي {position} على اللوحة!"
]

LOW_SCORE_RESPONSES = [
    "معلش يا صاحبي، المرة الجاية هتكسرها! 💪 استمر في المذاكرة!",
    "ولا يهمك! الدنيا مش آخرها! 😄 شد حيلك شوية وهتبقى تمام!",
    "طب ما تحاول تاني؟ 🙈 المذاكرة هي الحل!"
]
