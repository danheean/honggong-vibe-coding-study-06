# Backend 테스트 가이드

## 테스트 환경 설정

### 1. 가상환경 활성화

```bash
cd backend
source venv/bin/activate
```

### 2. 의존성 확인

```bash
pip list | grep -E "fastapi|uvicorn|pdfplumber"
```

## 단위 테스트

### PDF 텍스트 추출 테스트

```bash
python test_extraction.py
```

**예상 결과:**
```
============================================================
PDF 텍스트 추출 테스트
============================================================
파일: sample.pdf
크기: 13.49 MB

텍스트 추출 중...
✓ 추출 성공!
  - 페이지 수: 44
  - 텍스트 길이: 22,565자

------------------------------------------------------------
텍스트 미리보기 (처음 500자):
------------------------------------------------------------
[텍스트 내용...]
------------------------------------------------------------

✅ 테스트 성공!
```

## API 서버 테스트

### 1. 서버 실행

```bash
# 방법 1: 실행 스크립트 사용
./run.sh

# 방법 2: 직접 실행
uvicorn app.main:app --reload --port 8000
```

### 2. 헬스 체크

**요청:**
```bash
curl http://localhost:8000/api/health
```

**예상 응답:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "features": {
    "pdf_upload": true,
    "text_extraction": true,
    "ai_summarization": false
  }
}
```

### 3. PDF 업로드 테스트

**요청:**
```bash
curl -X POST http://localhost:8000/api/upload \
  -F "file=@../docs/sample/sample.pdf"
```

**예상 응답:**
```json
{
  "filename": "sample.pdf",
  "page_count": 44,
  "text_length": 22565,
  "text_preview": "무\n료\n특\n별\n판\n\n목차\nCHAPTER 01 1억 원을 버는 역제안 가이드 체험...",
  "processing_time": 2.5
}
```

## 에러 케이스 테스트

### 1. 잘못된 파일 형식

**요청:**
```bash
echo "test" > test.txt
curl -X POST http://localhost:8000/api/upload \
  -F "file=@test.txt"
rm test.txt
```

**예상 응답:**
```json
{
  "detail": "PDF 파일만 업로드 가능합니다."
}
```

**상태 코드:** 400

### 2. 파일 크기 초과 (21MB 파일)

**예상 응답:**
```json
{
  "detail": "파일 크기는 20MB 이하여야 합니다."
}
```

**상태 코드:** 413

### 3. 손상된 PDF 파일

**요청:**
```bash
echo "fake pdf content" > fake.pdf
curl -X POST http://localhost:8000/api/upload \
  -F "file=@fake.pdf"
rm fake.pdf
```

**예상 응답:**
```json
{
  "detail": "PDF 파일이 손상되었거나 지원하지 않는 형식입니다."
}
```

**상태 코드:** 422

## API 문서 확인

### Swagger UI

브라우저에서 http://localhost:8000/docs 접속

### ReDoc

브라우저에서 http://localhost:8000/redoc 접속

## 로그 확인

서버 실행 시 다음과 같은 로그가 출력됩니다:

```
2026-02-09 12:00:00 - app.main - INFO - ============================================================
2026-02-09 12:00:00 - app.main - INFO - AI PDF 요약 서비스 시작
2026-02-09 12:00:00 - app.main - INFO - TEXT_MODEL: upstage/solar-pro-3:free
2026-02-09 12:00:00 - app.main - INFO - MAX_FILE_SIZE: 20MB
2026-02-09 12:00:00 - app.main - INFO - API_TIMEOUT: 15초
2026-02-09 12:00:00 - app.main - INFO - ============================================================
2026-02-09 12:00:00 - app.main - INFO - CORS 허용 Origin: ['http://localhost:5173', 'http://localhost:3000']
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

PDF 업로드 시:
```
2026-02-09 12:01:00 - app.routers.pdf - INFO - PDF 업로드 시작: sample.pdf (14,155,776 bytes)
2026-02-09 12:01:00 - app.routers.pdf - INFO - 임시 파일 저장: /var/folders/.../tmp1234.pdf
2026-02-09 12:01:01 - app.services.pdf_extractor - INFO - PDF 열기 성공: 44페이지
2026-02-09 12:01:02 - app.services.pdf_extractor - INFO - 전체 텍스트 추출 완료: 22565자
2026-02-09 12:01:02 - app.routers.pdf - INFO - 처리 완료: sample.pdf - 44페이지, 22565자, 2.5초
2026-02-09 12:01:02 - app.routers.pdf - INFO - 임시 파일 삭제 완료: /var/folders/.../tmp1234.pdf
```

## 성능 테스트

### 벤치마크 목표

- PDF 업로드 시간: < 2초 (5MB 파일 기준)
- 텍스트 추출 시간: < 5초 (10페이지 기준)
- 전체 처리 시간: < 15초

### 샘플 PDF 결과

- 파일 크기: 13.49 MB
- 페이지 수: 44
- 처리 시간: ~2.5초
- 텍스트 길이: 22,565자

✅ 성능 목표 달성

## 문제 해결

### 가상환경 활성화 안 됨

```bash
deactivate
source venv/bin/activate
```

### 포트 이미 사용 중

```bash
# 8000 포트 사용 중인 프로세스 확인
lsof -i :8000

# 프로세스 종료
kill -9 <PID>
```

### 의존성 설치 오류

```bash
# 캐시 삭제 후 재설치
pip cache purge
pip install -r requirements.txt --no-cache-dir
```

### .env 파일 로드 안 됨

```bash
# .env 파일 경로 확인 (루트 디렉토리에 있어야 함)
ls -la ../.env

# config.py의 env_file 경로 확인
cat app/config.py | grep env_file
```

## 다음 단계

현재까지 구현 완료:
- ✅ PDF 파일 업로드
- ✅ 텍스트 추출 (pdfplumber)
- ✅ 파일 검증 (형식, 크기)
- ✅ 에러 핸들링
- ✅ CORS 설정

다음 단계:
- ⏳ AI 요약 서비스 구현
- ⏳ OpenRouter API 연동
- ⏳ Frontend 개발 및 연동
