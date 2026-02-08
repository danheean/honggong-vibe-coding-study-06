# AI PDF 요약 서비스 - Frontend

React + Vite + Tailwind CSS 기반의 PDF 업로드 및 요약 결과 표시 프론트엔드

## 기능

- 드래그 앤 드롭 파일 업로드 (react-dropzone)
- PDF 파일 검증 (최대 20MB, PDF만 허용)
- 로딩 상태 표시 (스피너 + 진행 단계)
- AI 요약 결과 표시 (불릿 포인트)
- 추출된 전체 텍스트 접기/펼치기
- 요약 텍스트 복사 기능
- 반응형 디자인 (모바일, 태블릿, 데스크톱)
- 한글 에러 메시지
- 접근성 지원 (ARIA 레이블, 키보드 네비게이션)

## 설치 및 실행

### 개발 서버 실행

```bash
npm install
npm run dev
```

서버: http://localhost:5173

### 빌드 (프로덕션)

```bash
npm run build
```

## 환경 변수

`.env` 파일:

```env
VITE_API_URL=http://localhost:8000
```

## 주요 컴포넌트

- **FileUpload** - 드래그 앤 드롭 파일 업로드
- **SummaryResult** - AI 요약 결과 표시
- **LoadingSpinner** - 로딩 인디케이터
- **ErrorMessage** - 에러 메시지

## 접근성

- ARIA 레이블 사용
- 키보드 네비게이션
- 포커스 링 표시
- 색상 대비 4.5:1 이상 (WCAG AA)

## 라이선스

MIT License
