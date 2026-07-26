"""
Anugrah Community - Password Strength Analyzer CLI

Enhanced version with loading animation
"""

import sys
import time
import threading
from utils.checker import evaluate_password


def print_banner() -> None:
    """Display application banner."""
    print("=" * 56)
    print("🔐 ANUGRAH COMMUNITY - PASSWORD SECURITY ANALYZER 🔐")
    print("=" * 56)


def get_password_input() -> str:
    """
    Get password input from user.

    :return: Password string
    """
    try:
        password = input("Masukkan password yang ingin dianalisis: ")
        return password.strip()
    except KeyboardInterrupt:
        print("\n[INFO] Program dihentikan oleh user.")
        sys.exit()


# ================== LOADING ANIMATION ==================

def loading_animation(message: str, stop_event: threading.Event) -> None:
    """
    Display spinner loading animation.

    :param message: Loading message
    :param stop_event: Thread control event
    """
    spinner = ["|", "/", "-", "\\"]
    idx = 0

    while not stop_event.is_set():
        print(f"\r{message} {spinner[idx % len(spinner)]}", end="")
        time.sleep(0.1)
        idx += 1

    print("\r" + " " * (len(message) + 5), end="\r")  # Clear line


def simulate_processing():
    """Simulate multi-step analysis process (hacker-style)."""
    steps = [
        "🔍 Scanning password structure...",
        "🧠 Calculating entropy...",
        "🔐 Checking breach database...",
        "⚙️ Evaluating security score..."
    ]

    for step in steps:
        print(step)
        time.sleep(0.6)


# ================== DISPLAY ==================

def display_strength_bar(score: int) -> None:
    """
    Display visual strength bar.

    :param score: Password score (0-100)
    """
    total_blocks = 20
    filled_blocks = int((score / 100) * total_blocks)
    bar = "█" * filled_blocks + "░" * (total_blocks - filled_blocks)

    print(f"\nStrength Meter : [{bar}] {score}/100")


def display_results(result: dict) -> None:
    """
    Display analysis results.

    :param result: Evaluation result dictionary
    """
    print("\n📊 HASIL ANALISIS PASSWORD")
    print("-" * 40)

    display_strength_bar(result["score"])
    print(f"🔎 Strength Level : {result['strength']}")
    print(f"🧠 Entropy Score : {result['entropy']} bits")

    if result["breached"]:
        print("⚠️  Status Breach : PASSWORD PERNAH BOCOR!")
    else:
        print("✅ Status Breach : Aman (tidak ditemukan di database)")

    if result["pattern_issues"]:
        print("\n⚠️ Pola Lemah Terdeteksi:")
        for issue in result["pattern_issues"]:
            print(f" - {issue}")

    if result["feedback"]:
        print("\n💡 Rekomendasi Perbaikan:")
        for fb in result["feedback"]:
            print(f" - {fb}")
    else:
        print("\n🎉 Password kamu sudah sangat kuat!")

    print("-" * 40)


# ================== MAIN ==================

def main():
    """Main application flow."""
    print_banner()

    password = get_password_input()

    if not password:
        print("❌ Password tidak boleh kosong.")
        return

    print("\n🚀 Initializing security scan...\n")

    # Start spinner thread
    stop_event = threading.Event()
    loader_thread = threading.Thread(
        target=loading_animation,
        args=("Processing", stop_event)
    )
    loader_thread.start()

    # Simulate processing steps
    simulate_processing()

    # Evaluate password
    result = evaluate_password(password)

    # Stop animation
    stop_event.set()
    loader_thread.join()

    print("✅ Analysis Complete!\n")

    # Show results
    display_results(result)


if __name__ == "__main__":
    main()