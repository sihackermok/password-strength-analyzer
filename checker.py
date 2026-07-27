"""
Anugrah Community - Password Checker Module

Core logic for:
- Password strength analysis
- Breach checking
- Feedback generation
"""

import re
import math
from typing import Dict, List


COMMON_PATTERNS = [
    "123", "password", "qwerty", "abc", "admin", "111", "000"
]


def generate_feedback(password: str) -> List[str]:
    """
    Generate feedback suggestions for improving password strength.

    :param password: User password
    :return: List of feedback strings
    """
    feedback = []

    if len(password) < 8:
        feedback.append("Password terlalu pendek (minimal 8 karakter).")

    if not re.search(r"[A-Z]", password):
        feedback.append("Tambahkan huruf kapital (A-Z).")

    if not re.search(r"[a-z]", password):
        feedback.append("Tambahkan huruf kecil (a-z).")

    if not re.search(r"\d", password):
        feedback.append("Tambahkan angka (0-9).")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        feedback.append("Tambahkan simbol (!@#$...).")

    for pattern in COMMON_PATTERNS:
        if pattern in password.lower():
            feedback.append(f"Hindari pola umum seperti '{pattern}'.")
            break

    if re.search(r"(.)\1{2,}", password):
        feedback.append("Hindari karakter berulang (contoh: aaa, 111).")

    return feedback


def estimate_entropy(password: str) -> float:
    """
    Estimate password entropy (simplified).

    :param password: User password
    :return: Entropy value
    """
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


def detect_human_patterns(password: str) -> List[str]:
    """
    Detect common human patterns in password.

    :param password: User password
    :return: List of detected pattern issues
    """
    issues = []

    if password.lower() in COMMON_PATTERNS:
        issues.append("Password termasuk daftar umum yang sering digunakan.")

    if re.search(r"(123|234|345|456|567|678|789)", password):
        issues.append("Terdapat pola angka berurutan.")

    if re.search(r"(qwerty|asdf|zxcv)", password.lower()):
        issues.append("Terdapat pola keyboard umum.")

    if re.search(r"(.)\1{2,}", password):
        issues.append("Terdapat karakter berulang.")

    return issues


def calculate_score(password: str) -> int:
    """
    Calculate password strength score (0-100).

    :param password: User password
    :return: Score integer
    """
    score = 0

    length = len(password)

    # Length score
    if length >= 12:
        score += 30
    elif length >= 8:
        score += 20
    else:
        score += 10

    # Complexity score
    if re.search(r"[A-Z]", password):
        score += 15
    if re.search(r"[a-z]", password):
        score += 15
    if re.search(r"\d", password):
        score += 15
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15

    # Penalty for patterns
    if any(p in password.lower() for p in COMMON_PATTERNS):
        score -= 20

    if re.search(r"(.)\1{2,}", password):
        score -= 10

    # Clamp score
    score = max(0, min(100, score))

    return score


def get_strength_label(score: int) -> str:
    """
    Convert score into strength label.

    :param score: Score integer
    :return: Strength label
    """
    if score < 40:
        return "Weak (Hacker Bait 🟥)"
    elif score < 60:
        return "Medium (Beginner Risk 🟧)"
    elif score < 80:
        return "Strong (Secure User 🟩)"
    else:
        return "Very Strong (Anugrah Elite 🔥)"


def analyze_strength(password: str) -> Dict:
    """
    Analyze password strength.

    :param password: User password
    :return: Dictionary result
    """
    if not password:
        return {
            "score": 0,
            "strength": "Invalid",
            "feedback": ["Password tidak boleh kosong."]
        }

    score = calculate_score(password)
    strength = get_strength_label(score)
    feedback = generate_feedback(password)

    return {
        "score": score,
        "strength": strength,
        "feedback": feedback
    }


def check_breach(password: str, breach_file: str) -> bool:
    """
    Check if password exists in breached database.

    :param password: User password
    :param breach_file: Path to breached passwords file
    :return: True if breached, False otherwise
    """
    try:
        with open(breach_file, "r", encoding="utf-8") as file:
            breached_set = set(line.strip() for line in file)

        return password in breached_set

    except FileNotFoundError:
        print("[WARNING] Breach file tidak ditemukan.")
        return False


def evaluate_password(password: str, breach_file: str = "data/breached_passwords.txt") -> Dict:
    """
    Full evaluation (strength + breach + entropy + pattern detection).

    :param password: User password
    :param breach_file: Path to breach file
    :return: Comprehensive result dictionary
    """
    strength_data = analyze_strength(password)
    breached = check_breach(password, breach_file)
    entropy = estimate_entropy(password)
    patterns = detect_human_patterns(password)

    return {
        "score": strength_data["score"],
        "strength": strength_data["strength"],
        "feedback": strength_data["feedback"],
        "breached": breached,
        "entropy": entropy,
        "pattern_issues": patterns
    }

def evaluate_password(password: str, breach_file: str = "data/breached_passwords.txt") -> dict:
    """
    Full evaluation (strength + breach + entropy + pattern detection)
    """
    strength_data = analyze_strength(password)
    breached = check_breach(password, breach_file)
    entropy = estimate_entropy(password)
    patterns = detect_human_patterns(password)

    return {
        "score": strength_data["score"],
        "strength": strength_data["strength"],
        "feedback": strength_data["feedback"],
        "breached": breached,
        "entropy": entropy,
        "pattern_issues": patterns
    }