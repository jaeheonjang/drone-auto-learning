# drone-auto-learning

드론 4종 강의 자동 재생 스크립트입니다.

## 실행 방법

`.env`에 계정 정보를 미리 입력 하세요.

```bash
python drone.py
```

실행하면 터미널에 보안문자 입력 프롬프트가 표시됩니다.

```text
보안문자를 입력해주세요:
```

> 중요: 보안문자는 자동 인식하지 않습니다. 브라우저에 표시된 보안문자를 터미널에 직접 입력하고 Enter를 누르면 다음 동작이 진행됩니다.

### 강의 번호 설정

[drone.py](./drone.py)의 `LECTURE_INDEX` 값을 수정합니다.

```python
LECTURE_INDEX = 1
```

`1`부터 시작합니다. 중간 강의부터 이어서 듣고 싶으면 원하는 번호로 변경합니다.

## 종료

강의 유지 루프는 계속 실행됩니다. 종료하려면 터미널에서 `Ctrl+C`를 누릅니다.

## 요구사항

- Python 3.12 권장
- Playwright Python 패키지
- Playwright Chromium 브라우저

## 설치

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## 계정 설정

> 필수: 실행 전에 프로젝트 루트에 `.env` 파일을 만들고 계정 정보를 입력해야 합니다.

`.env.example`을 참고해 `.env` 파일을 생성합니다.

```env
KOTSA_USER_ID=your_id
KOTSA_USER_PASSWORD=your_password
```

`.env`에는 실제 계정 정보가 들어가므로 커밋하지 않습니다.

환경변수로 직접 설정할 수도 있습니다. 환경변수가 있으면 `.env`보다 우선합니다.

```bash
export KOTSA_USER_ID=your_id
export KOTSA_USER_PASSWORD=your_password
```

## 테스트

```bash
python -m unittest test_drone.py
python -m py_compile drone.py test_drone.py
```
