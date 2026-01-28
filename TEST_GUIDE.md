# 로컬 테스트 가이드

이 문서는 로컬 환경(Mac)에서 챗봇을 테스트하는 방법을 설명합니다.

## 1. 가상환경 활성화 및 패키지 설치
이미 설치가 진행 중이거나 완료되었습니다. (터미널에서 확인)

```bash
cd SKN21_4th_1Team
source venv/bin/activate
```

## 2. 데이터베이스 초기화 (최초 1회)
Django의 기본 테이블(세션 등)을 생성합니다.

```bash
python legal_chat/manage.py migrate
```

## 3. 개발 서버 실행
```bash
python legal_chat/manage.py runserver
```

이제 웹 브라우저에서 [http://127.0.0.1:8000](http://127.0.0.1:8000) 접속하여 챗봇을 테스트할 수 있습니다.

## 4. (참고) 환경 변수
`.env` 파일이 `SKN21_4th_1Team/` 폴더 내에 존재해야 합니다.
- `OPENAI_API_KEY`
- `QDRANT_URL`
- `QDRANT_API_KEY`
- `QDRANT_COLLECTION_NAME`
