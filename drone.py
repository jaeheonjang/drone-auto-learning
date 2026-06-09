import os
import time
from pathlib import Path

from playwright.sync_api import Locator, TimeoutError, sync_playwright


LOGIN_URL = "https://edu.kotsa.or.kr/user/login/LoginForm.do"
MAIN_URL = "https://edu.kotsa.or.kr/user/Main.do"
LEARN_URL = "https://edu.kotsa.or.kr/user/learn/LearnUserMain.do?enrlNo=1538714"

LECTURE_INDEX = 1 # 중간부터 이어서 듣고 싶다면 1이 아닌 다른 숫자로 설정하세요. (1부터 시작)
KEEP_ALIVE_INTERVAL_SECONDS = 10 * 60
COURSE_TITLE = "무인동력비행장치 4종(무인멀티콥터, 2026)"


def load_settings() -> dict[str, str]:
    env_path = Path(__file__).with_name(".env")
    settings: dict[str, str] = {}

    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)
            settings[key.strip()] = value.strip().strip("\"'")

    user_id = os.getenv("KOTSA_USER_ID") or settings.get("KOTSA_USER_ID")
    user_password = os.getenv("KOTSA_USER_PASSWORD") or settings.get("KOTSA_USER_PASSWORD")

    if not user_id or not user_password:
        raise RuntimeError(
            ".env 파일에 KOTSA_USER_ID와 KOTSA_USER_PASSWORD를 설정해주세요."
        )

    return {
        "user_id": user_id,
        "user_password": user_password,
    }


def click_if_visible(locator: Locator, timeout_ms: int = 1_500) -> bool:
    try:
        locator.click(timeout=timeout_ms)
        return True
    except TimeoutError:
        return False


def login(page) -> None:
    settings = load_settings()

    page.goto(LOGIN_URL)
    page.get_by_role("textbox", name="아이디를 입력해주세요").fill(settings["user_id"])
    page.get_by_role("textbox", name="비밀번호를 입력해주세요").fill(
        settings["user_password"]
    )

    captcha = input("보안문자를 입력해주세요: ").strip()
    page.get_by_role("textbox", name="보안문자를 입력해주세요").fill(captcha)
    page.get_by_label("로그인").get_by_role("link", name="로그인").click()
    page.wait_for_url(MAIN_URL, timeout=120_000)


def open_lecture(page, lecture_index: int = LECTURE_INDEX) -> None:
    page.goto(LEARN_URL)

    click_if_visible(page.locator("span").first)
    click_if_visible(page.get_by_role("button", name="확인"))
    click_if_visible(page.get_by_role("button", name="확인"))

    learning_frame = page.frame_locator('iframe[name="learningFrame"]')
    click_if_visible(learning_frame.get_by_role("link", name="학습하기"), timeout_ms=10_000)
    learning_frame.locator(
        f"tr:nth-child({lecture_index}) > td:nth-child(8) > .btn-sm"
    ).click(timeout=10_000)


def keep_learning_until_stopped(page) -> None:
    learning_frame = page.frame_locator('iframe[name="learningFrame"]')
    last_keep_alive_at = 0.0

    while True:
        click_if_visible(learning_frame.get_by_role("button", name="Play Video"))
        click_if_visible(learning_frame.get_by_role("button", name="확인"))

        now = time.monotonic()
        if now - last_keep_alive_at >= KEEP_ALIVE_INTERVAL_SECONDS:
            click_if_visible(page.locator("div").filter(has_text=COURSE_TITLE).first)
            last_keep_alive_at = now

        time.sleep(5)


def main() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        login(page)
        open_lecture(page)
        keep_learning_until_stopped(page)


if __name__ == "__main__":
    main()
