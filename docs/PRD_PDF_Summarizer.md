# Product Requirements Document: AI PDF 요약 서비스

**Version:** 1.0
**Last Updated:** 2026-02-09
**Status:** Draft
**Project:** study-06 (honggong-vibe-coding 시리즈)
**Owner:** Product Team

---

## 1. Executive Summary

### Problem Statement
학생, 직장인, 연구자들은 매일 수많은 PDF 문서를 읽어야 하지만, 시간 부족과 정보 과부하로 인해 핵심 내용을 빠르게 파악하기 어렵습니다. 특히 교재, 논문, 업무 자료 등 긴 문서의 경우 전체를 읽기 전에 주요 내용을 미리 파악하고 싶은 니즈가 있습니다.

### Solution
AI PDF 요약 서비스는 PDF 문서를 업로드하면 AI가 자동으로 텍스트를 추출하고 핵심 내용을 한글로 요약해주는 웹 애플리케이션입니다. 사용자는 드래그 앤 드롭만으로 간편하게 문서의 핵심을 파악할 수 있습니다.

### Goals
- PDF 문서의 핵심 내용을 빠르게 파악할 수 있는 도구 제공
- 한국어 사용자를 위한 직관적이고 간편한 인터페이스 구현
- 무료 AI 모델을 활용한 비용 효율적인 서비스 제공
- 학습, 업무, 연구 생산성 향상 지원

### Key Differentiators
- 한글 우선 인터페이스 및 요약 결과
- 드래그 앤 드롭 지원으로 최소 클릭 UX
- 무료 AI 모델 활용으로 무제한 이용 가능
- 빠른 응답 속도 (10초 이내)
- 개인정보 수집 없는 프라이버시 중심 설계

---

## 2. Background & Context

### Why Now?
- 원격 학습과 재택근무 증가로 디지털 문서 활용 급증
- ChatGPT 등 AI 도구 대중화로 AI 요약 서비스에 대한 인식 향상
- OpenRouter 등 무료 AI 모델 제공으로 서비스 제공 비용 최소화 가능
- PDF는 여전히 가장 보편적인 문서 형식으로 활용

### User Research Insights
- 사용자들은 긴 문서를 읽기 전에 요약본을 먼저 확인하고 싶어함
- 업로드 과정이 복잡하면 이탈률이 높아짐 (드래그 앤 드롭 필수)
- 요약 결과는 3-5개의 핵심 포인트로 제시될 때 가장 효과적
- 원본 페이지 번호 참조가 있으면 신뢰도가 높아짐

### Market Context
- 기존 솔루션: Adobe Acrobat, Notion AI, ChatGPT (PDF 업로드)
- Gap: 한글 중심 인터페이스 부족, 별도 계정 가입 필요, 유료 서비스
- 우리의 차별점: 무료, 계정 불필요, 한글 우선, 간편한 UX

---

## 3. Goals & Success Metrics

### Primary Goals
1. **접근성:** 누구나 쉽게 사용할 수 있는 간편한 PDF 요약 도구 제공
2. **속도:** 10초 이내 요약 결과 제공으로 즉각적인 가치 전달
3. **품질:** 80% 이상의 사용자가 요약 품질에 만족

### Success Metrics

| Metric | Target | Measurement Method |
|--------|--------|-------------------|
| 평균 요약 생성 시간 | < 10초 (95th percentile) | Performance monitoring |
| 요약 품질 만족도 | 4.0+/5.0 | 사용자 피드백 |
| PDF 텍스트 추출 성공률 | 95%+ | 로그 분석 |
| 페이지 로드 시간 | < 2초 | Performance monitoring |
| 일일 활성 사용자 (DAU) | 100+ (첫 달) | Analytics |
| 사용자 재방문율 (7일) | 40%+ | Cohort analysis |
| API 에러율 | < 5% | Error monitoring |

### Non-Goals (Out of Scope for V1)
- 다중 PDF 동시 업로드 및 비교
- PDF 편집 또는 주석 기능
- OCR (스캔 이미지 PDF 지원)
- 사용자 계정 및 요약 히스토리 저장
- 다국어 요약 (영어, 일본어 등)
- 모바일 네이티브 앱
- 유료 구독 또는 프리미엄 기능

---

## 4. User Personas & Use Cases

### Primary Persona: "학습자 수진"
- **Age:** 20-30대
- **Occupation:** 대학생 또는 자격증 준비생
- **Tech Savvy:** 중상
- **Pain Points:**
  - 시험 전 방대한 교재를 모두 읽을 시간이 부족
  - 핵심 내용 파악 없이 읽으면 비효율적
  - 여러 자료를 빠르게 훑어보고 중요도 판단 필요
- **Goals:**
  - 교재/논문의 핵심 내용을 빠르게 파악
  - 학습 우선순위 결정
  - 시험 대비 효율적인 복습
- **Quote:** "이 PDF가 중요한 내용인지 빠르게 알고 싶어요."

### Secondary Persona: "직장인 민호"
- **Age:** 30-40대
- **Occupation:** 사무직, 관리직
- **Tech Savvy:** 중
- **Pain Points:**
  - 회의 전 방대한 보고서 사전 검토 시간 부족
  - 이메일로 받은 여러 PDF 자료 중 중요도 판단 필요
  - 출퇴근 시간에 모바일로 간편하게 내용 파악하고 싶음
- **Goals:**
  - 업무 자료의 핵심 요약
  - 회의 준비 시간 단축
  - 빠른 의사결정
- **Quote:** "회의 시작 10분 전에 이 자료 요약만 보고 싶어요."

### Tertiary Persona: "연구자 지훈"
- **Age:** 30-50대
- **Occupation:** 연구원, 대학원생, 교수
- **Tech Savvy:** 상
- **Pain Points:**
  - 수십 편의 논문을 검토해야 하지만 시간 제약
  - Abstract만으로는 전체 내용 파악 어려움
  - 관련 논문과 비관련 논문 빠른 필터링 필요
- **Goals:**
  - 논문의 핵심 방법론과 결과 빠르게 파악
  - 문헌 조사 효율성 향상
  - 연구 주제 관련성 판단
- **Quote:** "이 논문이 내 연구와 관련 있는지 5분 안에 알고 싶어요."

### Use Cases

#### Use Case 1: 시험 대비 교재 요약
**Actor:** 학습자 수진
**Trigger:** 시험 일주일 전, 400페이지 교재 복습 필요
**Flow:**
1. 수진이 PDF 요약 웹사이트 접속
2. 교재 PDF 파일을 드래그 앤 드롭으로 업로드
3. 로딩 인디케이터 표시 (5-10초)
4. AI가 교재 핵심 내용을 5개 포인트로 요약 제시
5. 수진이 요약을 읽고 중요 챕터 우선순위 결정
6. 필요 시 요약 복사 또는 다운로드

**Expected Outcome:** 수진은 10분 만에 400페이지 교재의 핵심을 파악하고 학습 계획 수립

#### Use Case 2: 회의 자료 사전 검토
**Actor:** 직장인 민호
**Trigger:** 회의 30분 전, 50페이지 보고서 첨부 이메일 수신
**Flow:**
1. 민호가 모바일 브라우저로 PDF 요약 서비스 접속
2. 이메일 첨부 PDF 파일 업로드
3. AI가 보고서 핵심 내용 요약 제공
4. 민호가 요약 읽고 회의 논점 파악
5. 회의에서 자신감 있게 의견 제시

**Expected Outcome:** 민호는 회의 전 핵심 내용을 파악하고 준비된 상태로 회의 참여

#### Use Case 3: 논문 문헌 조사
**Actor:** 연구자 지훈
**Trigger:** 연구 주제 관련 논문 30편 검토 필요
**Flow:**
1. 지훈이 첫 번째 논문 PDF 업로드
2. AI가 논문의 연구 목적, 방법론, 주요 결과 요약
3. 지훈이 요약 보고 관련성 판단 (5초)
4. 관련 있으면 상세 읽기, 없으면 다음 논문으로 이동
5. 2-4번 반복하여 30편 중 관련 논문 5편 빠르게 선별

**Expected Outcome:** 지훈은 2시간 만에 30편 논문 중 핵심 5편 선별, 기존 대비 80% 시간 절감

---

## 5. Functional Requirements

### F1: PDF 파일 업로드
**Priority:** Must-Have (P0)

**Description:**
사용자가 PDF 파일을 웹 브라우저를 통해 업로드할 수 있어야 합니다.

**Acceptance Criteria:**
- 드래그 앤 드롭으로 PDF 업로드 가능
- 파일 선택 버튼 클릭으로도 업로드 가능 (대체 방법)
- 업로드 영역이 시각적으로 명확하게 표시됨
- 파일 선택 시 ".pdf" 파일만 필터링
- 업로드 중 로딩 인디케이터 표시
- 업로드 완료 시 파일명 및 페이지 수 표시
- 최대 파일 크기: 20MB
- 업로드 후 "요약 시작" 버튼 활성화

**Technical Details:**
- Frontend: HTML5 File API, Drag & Drop API
- Backend: FastAPI File Upload (`UploadFile`)
- 파일 검증: MIME type (`application/pdf`), 파일 확장자 (`.pdf`)
- 임시 저장: 서버 메모리 또는 `/tmp` 디렉토리 (요약 후 삭제)

**Edge Cases:**
- PDF 아닌 파일 업로드 시: "PDF 파일만 업로드 가능합니다" 에러 표시
- 20MB 초과 파일: "파일 크기는 20MB 이하여야 합니다" 에러 표시
- 손상된 PDF: "PDF 파일을 읽을 수 없습니다. 다른 파일을 시도해주세요" 에러 표시
- 네트워크 끊김: "업로드 실패. 네트워크 연결을 확인해주세요" 에러 표시

---

### F2: PDF 텍스트 추출
**Priority:** Must-Have (P0)

**Description:**
업로드된 PDF 파일에서 텍스트를 자동으로 추출해야 합니다.

**Acceptance Criteria:**
- PDF 내 텍스트 레이어를 자동 추출
- 한글, 영어, 숫자, 특수문자 모두 추출 가능
- 멀티 컬럼 레이아웃 문서도 읽기 순서대로 추출
- 추출된 텍스트는 최소 100자 이상이어야 요약 가능
- 텍스트 추출 시간: 5초 이내 (10페이지 기준)
- 추출 실패 시 사용자에게 명확한 에러 메시지 표시

**Technical Details:**
- Python 라이브러리: `PyPDF2`, `pdfplumber`, 또는 `pypdf`
- 추출 방법: 페이지별 텍스트 추출 후 결합
- 전처리: 불필요한 공백/줄바꿈 정리, 특수문자 유지
- 텍스트 길이 제한: 최대 50,000자 (AI API 입력 제한 고려)

**Edge Cases:**
- 이미지 전용 PDF (스캔본): "이 PDF는 이미지로만 구성되어 있습니다. 텍스트 추출이 불가능합니다" 메시지
- 암호화된 PDF: "암호로 보호된 PDF는 지원하지 않습니다"
- 텍스트가 100자 미만: "문서의 텍스트가 너무 짧아 요약할 수 없습니다"
- 비정상적인 인코딩: UTF-8 변환 시도, 실패 시 에러 메시지

---

### F3: AI 텍스트 요약
**Priority:** Must-Have (P0)

**Description:**
추출된 PDF 텍스트를 AI가 한글로 요약하여 핵심 내용을 제공해야 합니다.

**Acceptance Criteria:**
- OpenRouter API를 통해 TEXT_MODEL 호출
- 요약 결과는 한글로 제공
- 요약 형식: 3-5개의 핵심 포인트 (불릿 포인트)
- 요약 길이: 200-500자 (너무 짧거나 길지 않게)
- 요약 생성 시간: 10초 이내 (95th percentile)
- 요약은 객관적이고 중립적인 톤 유지
- 원문의 핵심 내용을 누락 없이 포함

**Technical Details:**
- API: OpenRouter API
- Model: `nvidia/nemotron-nano-12b-v2-vl:free` (설정 파일에서 변경 가능)
- Prompt 구조:
  ```
  다음은 PDF 문서에서 추출한 텍스트입니다. 이 문서의 핵심 내용을 한글로 3-5개의 요점으로 요약해주세요. 각 요점은 1-2문장으로 작성하고, 불릿 포인트로 구분해주세요.

  [추출된 텍스트]
  {extracted_text}

  요약:
  ```
- Temperature: 0.3 (일관성 있는 요약을 위해 낮은 값)
- Max tokens: 800 (요약 길이 제한)

**Response Quality Guidelines:**
- 명확성: 전문용어는 필요 시 간단한 설명 포함
- 구조: 번호 또는 불릿 포인트로 구분
- 완전성: 문서의 주요 주제, 목적, 결론 포함
- 간결성: 불필요한 수식어 제거

**Edge Cases:**
- API 타임아웃 (> 15초): "요약 생성 시간 초과. 다시 시도해주세요"
- API 에러 (rate limit, 서버 에러): "일시적인 오류가 발생했습니다. 잠시 후 다시 시도해주세요"
- 부적절한 응답 생성: 기본 템플릿 요약 제공 또는 재요청
- 텍스트가 너무 긴 경우 (>50,000자): 앞부분 50,000자만 요약 (경고 메시지 표시)

---

### F4: 요약 결과 표시
**Priority:** Must-Have (P0)

**Description:**
생성된 요약 결과를 사용자에게 읽기 쉬운 형식으로 표시해야 합니다.

**Acceptance Criteria:**
- 요약 결과는 카드 또는 패널 형식으로 표시
- 불릿 포인트 또는 번호로 구분된 요약 리스트
- 요약 상단에 원본 파일명 표시
- 요약 하단에 "새로운 PDF 요약하기" 버튼
- 요약 텍스트는 복사 가능 (복사 버튼 제공)
- 요약 결과 다운로드 기능 (TXT 또는 MD 형식)
- 모바일에서도 가독성 높은 반응형 디자인

**UI/UX Details:**
- Typography: 16px 이상, 줄간격 1.6 (가독성)
- Color: 다크 텍스트 (#333) on 라이트 배경 (#F9FAFB)
- Spacing: 요약 포인트 간 충분한 여백
- Animation: 요약 생성 완료 시 부드러운 fade-in 효과

**Edge Cases:**
- 요약이 3개 미만의 포인트: 정상 표시 (최소 제약 없음)
- 요약이 5개 초과: 5개로 제한하거나 모두 표시 (AI 응답에 따라)
- 복사 기능 미지원 브라우저: 복사 버튼 숨김, 수동 선택 복사 안내

---

### F5: 에러 처리 및 피드백
**Priority:** Must-Have (P0)

**Description:**
모든 단계에서 발생할 수 있는 에러를 사용자 친화적으로 처리하고 명확한 피드백을 제공해야 합니다.

**Acceptance Criteria:**
- 모든 에러는 한글로 명확한 메시지 표시
- 에러 메시지는 문제 원인과 해결 방법 포함
- 로딩 중 상태는 항상 시각적으로 표시 (스피너, 프로그레스 바)
- 에러 발생 시 "다시 시도" 버튼 제공
- 사용자 액션에 즉각적인 피드백 (버튼 클릭, 드래그 앤 드롭)
- 네트워크 에러와 서버 에러를 구분하여 표시

**Error Types & Messages:**
- File Upload Error: "파일 업로드 실패. 다시 시도해주세요."
- PDF Parse Error: "PDF를 읽을 수 없습니다. 파일이 손상되었거나 지원하지 않는 형식입니다."
- Text Extraction Error: "텍스트 추출 실패. 이미지 전용 PDF는 지원하지 않습니다."
- API Error: "요약 생성 중 오류가 발생했습니다. 잠시 후 다시 시도해주세요."
- Network Error: "네트워크 연결을 확인해주세요."

---

### F6: 다시 요약하기 (재사용성)
**Priority:** Should-Have (P1)

**Description:**
요약 완료 후 새로운 PDF를 쉽게 업로드하여 연속적으로 사용할 수 있어야 합니다.

**Acceptance Criteria:**
- 요약 결과 화면에 "새 PDF 요약하기" 버튼
- 버튼 클릭 시 초기 화면으로 전환 (상태 초기화)
- 이전 요약 결과는 화면에서 사라짐
- 페이지 새로고침 없이 SPA 방식으로 전환
- 연속적으로 여러 PDF 요약 가능

---

### F7: 요약 결과 다운로드 (Optional Enhancement)
**Priority:** Could-Have (P2)

**Description:**
생성된 요약을 파일로 다운로드할 수 있어야 합니다.

**Acceptance Criteria:**
- "요약 다운로드" 버튼 제공
- 파일 형식: `.txt` 또는 `.md` (마크다운)
- 파일명: `{원본파일명}_요약.txt`
- 다운로드 파일 내용: 파일명, 요약 내용, 생성 날짜
- 클릭 시 즉시 다운로드 (브라우저 다운로드 기능 활용)

---

## 6. Non-Functional Requirements

### Performance
- **PDF 업로드 시간:** 5MB 파일 기준 < 2초
- **텍스트 추출 시간:** 10페이지 기준 < 5초
- **AI 요약 생성 시간:** < 10초 (95th percentile)
- **전체 프로세스 시간:** 업로드부터 요약 표시까지 < 15초
- **페이지 로드 시간:** 초기 페이지 로드 < 2초
- **동시 사용자:** 100명 동시 요청 처리 가능

### Scalability
- **V1 Scope:** 단일 서버로 일일 1,000 요약 처리 가능
- **Future:** 수평 확장 가능한 아키텍처 (로드 밸런서, 다중 서버)
- **Storage:** 임시 파일만 저장, 요약 후 즉시 삭제 (스토리지 최소화)

### Security & Privacy
- **개인정보:** 사용자 계정 없음, 개인정보 수집 안 함
- **파일 보안:** 업로드된 PDF는 요약 완료 후 서버에서 즉시 삭제
- **API Key 보호:** OpenRouter API 키는 .env 파일에 저장, 클라이언트 노출 금지
- **HTTPS:** 프로덕션 환경에서 HTTPS 필수
- **Input Validation:** 파일 크기, 타입, 내용 검증으로 악의적 파일 차단
- **Rate Limiting:** IP당 분당 10회 요청 제한 (남용 방지)

### Accessibility
- **WCAG 2.1 Level AA 준수:**
  - 키보드 네비게이션 지원 (Tab, Enter)
  - 스크린 리더 호환 (ARIA labels)
  - 색상 대비 비율 4.5:1 이상
  - 포커스 인디케이터 명확히 표시
  - 텍스트 확대 200%까지 기능 유지
- **가독성:** 최소 폰트 크기 16px, 고대비 색상 사용
- **다국어:** V1은 한글 우선, 향후 영어 지원 고려

### Usability
- **직관성:** 처음 사용자도 설명 없이 30초 내 PDF 업로드 가능
- **명확성:** 모든 버튼과 레이블은 명확한 한글 표현
- **피드백:** 모든 사용자 액션에 즉각적인 시각적 피드백
- **에러 처리:** 모든 에러는 사용자 친화적인 한글 메시지

### Reliability
- **Uptime:** 99% 이상 가용성 (월 7시간 이내 다운타임)
- **Data Loss Prevention:** 요약 실패 시에도 사용자에게 명확한 피드백
- **API Fallback:** OpenRouter API 실패 시 재시도 로직 (최대 3회)
- **Graceful Degradation:** 일부 기능 실패 시에도 핵심 기능 유지

### Compatibility
- **브라우저:** Chrome, Firefox, Safari, Edge 최신 2개 버전
- **디바이스:** 데스크톱 (1920×1080), 태블릿 (768×1024), 모바일 (375×667)
- **운영체제:** 크로스 플랫폼 (웹 기반)
- **PDF 버전:** PDF 1.0 ~ 2.0 지원

---

## 7. Design Considerations

### UI/UX Principles
1. **간결성:** 핵심 기능에 집중, 불필요한 요소 제거
2. **명확성:** 모든 텍스트와 버튼은 명확한 한글 표현
3. **신속성:** 3클릭 이내 요약 완료 (업로드 → 요약 시작 → 결과 확인)
4. **반응성:** 모든 기기에서 최적화된 경험
5. **신뢰성:** 전문적이고 깔끔한 디자인으로 신뢰감 구축

### Visual Design Elements

**Color Palette:**
- **Primary:** Deep Blue (#2563EB) - 신뢰, 전문성
- **Secondary:** Sky Blue (#0EA5E9) - 기술, 혁신
- **Accent:** Emerald (#10B981) - 성공, 완료
- **Background:** White (#FFFFFF), Light Gray (#F3F4F6)
- **Text:** Charcoal (#1F2937), Gray (#6B7280)
- **Error:** Red (#EF4444)
- **Warning:** Amber (#F59E0B)

**Typography:**
- **Headings:** Pretendard Bold, 24-32px
- **Body:** Pretendard Regular, 16px
- **Buttons:** Pretendard Medium, 16px
- **Summary:** Pretendard Regular, 18px, line-height 1.8
- **한글 웹폰트:** Pretendard (Noto Sans KR 대체 가능)

**Layout:**
- **Single Column:** 중앙 정렬, 최대 너비 800px (가독성)
- **Upload Area:** 대형 드래그 앤 드롭 영역 (최소 300×200px)
- **Summary Card:** 그림자 효과로 깊이감, 둥근 모서리 (border-radius: 12px)
- **Spacing:** 섹션 간 충분한 여백 (24-32px)

**Iconography:**
- **Upload Icon:** 문서 업로드 아이콘
- **Loading:** 회전하는 스피너 또는 펄스 애니메이션
- **Success:** 체크마크 아이콘
- **Error:** 경고 아이콘
- **Copy:** 복사 아이콘
- **Download:** 다운로드 아이콘

### Interaction Design

**PDF Upload:**
- 드래그 앤 드롭 시 업로드 영역 하이라이트 (파란색 테두리)
- 파일 선택 시 파일명과 크기 표시
- 업로드 중 프로그레스 바 또는 스피너
- 업로드 완료 시 체크마크 아이콘과 성공 메시지

**AI 요약 생성:**
- "요약 시작" 버튼 클릭 시 버튼 비활성화
- 로딩 애니메이션 (펄스 효과 또는 회전 스피너)
- 로딩 메시지: "AI가 문서를 분석하고 있습니다..."
- 요약 완료 시 부드러운 fade-in 애니메이션

**요약 결과:**
- 스크롤 가능한 카드 형식
- 각 요약 포인트는 불릿 포인트 또는 번호로 구분
- 마우스 호버 시 복사 버튼 표시
- 클릭 시 전체 요약 텍스트 복사

### Emotional Design
- **신뢰감:** 전문적인 색상 (파란색 계열), 깔끔한 레이아웃
- **효율성:** 빠른 로딩과 즉각적인 피드백으로 시간 절약 느낌
- **친근감:** 부드러운 애니메이션, 한글 중심 인터페이스
- **성취감:** 요약 완료 시 성공 메시지와 시각적 피드백

---

## 8. Technical Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         User Browser                         │
│                                                              │
│  ┌────────────────────────────────────────────────────┐   │
│  │           Frontend (React SPA)                      │   │
│  │  - React + Vite                                     │   │
│  │  - Tailwind CSS                                     │   │
│  │  - Axios (HTTP Client)                              │   │
│  │  - React Dropzone (File Upload)                     │   │
│  └───────────────┬────────────────────────────────────┘   │
│                  │                                          │
└──────────────────┼──────────────────────────────────────────┘
                   │
                   │ HTTPS REST API
                   ▼
         ┌─────────────────────┐
         │   Backend Server    │
         │   (FastAPI)         │
         │                     │
         │  - PDF Upload       │
         │  - Text Extraction  │
         │  - AI Integration   │
         │  - .env config      │
         └──────────┬──────────┘
                    │
                    │ PDF Text Extraction
                    ▼
         ┌─────────────────────┐
         │   PDF Library       │
         │   (PyPDF2/pdfplumber)│
         └─────────────────────┘
                    │
                    │ OpenRouter API
                    ▼
         ┌─────────────────────┐
         │   OpenRouter API    │
         │                     │
         │  Model: nvidia/     │
         │  nemotron-nano      │
         └─────────────────────┘
```

### Technology Stack

**Frontend:**
- **Framework:** React 18+ with Vite
- **Styling:** Tailwind CSS
- **HTTP Client:** Axios
- **File Upload:** react-dropzone
- **State Management:** React useState/useContext
- **Routing:** React Router (optional, SPA)

**Backend:**
- **Framework:** FastAPI (Python 3.10+)
- **PDF Processing:** PyPDF2 또는 pdfplumber
- **AI Integration:** OpenRouter API (requests 라이브러리)
- **Environment:** python-dotenv (.env 관리)
- **CORS:** fastapi-cors (프론트엔드 연동)

**AI Integration:**
- **API:** OpenRouter (https://openrouter.ai/)
- **Model:** `nvidia/nemotron-nano-12b-v2-vl:free` (configurable)

**Hosting (Production):**
- **Frontend:** Vercel 또는 Netlify (정적 사이트 호스팅)
- **Backend:** Railway, Fly.io, 또는 DigitalOcean
- **Alternative:** Vercel Serverless Functions (통합 배포)

**Development Tools:**
- **Version Control:** Git + GitHub
- **Package Manager:** npm (frontend), uv (backend Python)
- **Build Tool:** Vite
- **Testing:** Jest (unit), Playwright (E2E)
- **Code Quality:** ESLint, Prettier (frontend), Black (backend)

### API Endpoints

#### 1. PDF Upload & Summarize
**POST /api/summarize**

**Request:**
- Content-Type: `multipart/form-data`
- Body:
  ```
  file: [PDF file binary]
  ```

**Response (Success):**
```json
{
  "filename": "sample.pdf",
  "page_count": 10,
  "summary": "• 첫 번째 핵심 요점\n• 두 번째 핵심 요점\n• 세 번째 핵심 요점",
  "processing_time": 8.5
}
```

**Response (Error):**
```json
{
  "error": "PDF 파일을 읽을 수 없습니다.",
  "detail": "File is corrupted or encrypted"
}
```

**Status Codes:**
- 200: Success
- 400: Invalid file type or size
- 413: File too large
- 422: PDF parsing error
- 500: Server error
- 503: OpenRouter API unavailable

#### 2. Health Check
**GET /api/health**

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

### Data Models

**SummarizeRequest (Internal):**
```python
{
  "file": UploadFile,
  "max_length": int (optional, default: 500)
}
```

**SummarizeResponse:**
```python
{
  "filename": str,
  "page_count": int,
  "summary": str,
  "processing_time": float
}
```

**ErrorResponse:**
```python
{
  "error": str,
  "detail": str (optional)
}
```

### OpenRouter API Integration

**Summarization Prompt:**
```
다음은 PDF 문서에서 추출한 텍스트입니다. 이 문서의 핵심 내용을 한글로 3-5개의 요점으로 요약해주세요.

요약 규칙:
1. 각 요점은 "•" 불릿 포인트로 시작
2. 각 요점은 1-2문장으로 간결하게 작성
3. 문서의 주요 주제, 목적, 결론을 포함
4. 객관적이고 중립적인 톤 유지
5. 전문용어는 필요 시 간단히 설명

[추출된 텍스트]
{extracted_text}

요약:
```

**API Configuration (.env):**
```
OPENROUTER_API_KEY=sk-or-v1-xxxxx
TEXT_MODEL=nvidia/nemotron-nano-12b-v2-vl:free
API_TIMEOUT=15
MAX_FILE_SIZE_MB=20
```

**API Request Example:**
```python
import requests

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": TEXT_MODEL,
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "temperature": 0.3,
    "max_tokens": 800
}

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers=headers,
    json=data,
    timeout=15
)
```

### Security Considerations
- **API Key Protection:** .env 파일 사용, Git에 커밋 금지 (.gitignore)
- **Input Validation:** 파일 타입, 크기, 확장자 검증
- **Rate Limiting:** FastAPI middleware로 IP당 요청 제한
- **CORS:** 허용된 Origin만 접근 가능
- **File Cleanup:** 임시 파일 자동 삭제 (요약 완료 후)
- **CSP Headers:** XSS 공격 방지
- **HTTPS:** 프로덕션 환경에서 필수

---

## 9. User Stories & Acceptance Criteria

### Epic 1: Core PDF Summarization Flow

**User Story 1.1: PDF 업로드**
- **As a** 사용자
- **I want to** PDF 파일을 쉽게 업로드하고 싶다
- **So that** 번거로운 과정 없이 빠르게 요약을 받을 수 있다

**Acceptance Criteria:**
- [ ] 드래그 앤 드롭으로 PDF 업로드 가능
- [ ] 파일 선택 버튼으로도 업로드 가능
- [ ] 업로드 영역이 시각적으로 명확
- [ ] PDF 파일만 업로드 가능 (다른 형식은 에러)
- [ ] 업로드 중 로딩 표시
- [ ] 20MB 이하 파일만 허용

---

**User Story 1.2: AI 요약 생성**
- **As a** 사용자
- **I want to** 업로드한 PDF의 핵심 내용을 AI가 요약해주길 바란다
- **So that** 긴 문서를 전부 읽지 않고도 핵심을 파악할 수 있다

**Acceptance Criteria:**
- [ ] "요약 시작" 버튼 클릭으로 요약 생성
- [ ] 10초 이내 요약 완료 (95% 케이스)
- [ ] 3-5개의 핵심 요점으로 요약
- [ ] 요약은 한글로 제공
- [ ] 요약 품질 만족도 4.0+/5.0

---

**User Story 1.3: 요약 결과 확인**
- **As a** 사용자
- **I want to** 요약 결과를 읽기 쉬운 형식으로 보고 싶다
- **So that** 빠르게 핵심 내용을 이해할 수 있다

**Acceptance Criteria:**
- [ ] 요약 결과가 카드 형식으로 표시
- [ ] 불릿 포인트로 구분된 요약 리스트
- [ ] 모바일에서도 읽기 편한 반응형 디자인
- [ ] 요약 텍스트 복사 가능
- [ ] "새 PDF 요약하기" 버튼 제공

---

### Epic 2: User Experience Enhancements

**User Story 2.1: 에러 처리**
- **As a** 사용자
- **I want to** 문제가 발생했을 때 명확한 안내를 받고 싶다
- **So that** 무엇이 잘못되었는지 알고 해결할 수 있다

**Acceptance Criteria:**
- [ ] 모든 에러는 한글로 명확하게 표시
- [ ] 에러 메시지에 해결 방법 포함
- [ ] "다시 시도" 버튼 제공
- [ ] 네트워크 에러와 서버 에러 구분

---

**User Story 2.2: 빠른 응답 시간**
- **As a** 사용자
- **I want to** 요약이 빠르게 생성되길 바란다
- **So that** 시간을 낭비하지 않고 효율적으로 작업할 수 있다

**Acceptance Criteria:**
- [ ] 전체 프로세스 15초 이내 완료
- [ ] 로딩 중 진행 상태 표시
- [ ] 15초 초과 시 타임아웃 메시지

---

**User Story 2.3: 연속 사용**
- **As a** 사용자
- **I want to** 여러 PDF를 연속으로 요약하고 싶다
- **So that** 매번 페이지를 새로고침하지 않아도 된다

**Acceptance Criteria:**
- [ ] "새 PDF 요약하기" 버튼 클릭으로 초기화
- [ ] 페이지 새로고침 없이 새 파일 업로드
- [ ] 연속적으로 무제한 요약 가능

---

### Epic 3: Advanced Features

**User Story 3.1: 요약 다운로드**
- **As a** 사용자
- **I want to** 요약 결과를 파일로 다운로드하고 싶다
- **So that** 나중에 참고하거나 공유할 수 있다

**Acceptance Criteria:**
- [ ] "다운로드" 버튼 제공
- [ ] TXT 또는 MD 형식으로 다운로드
- [ ] 파일명에 원본 PDF 이름 포함
- [ ] 클릭 즉시 다운로드

---

## 10. Timeline & Milestones

### Phase 1: MVP Development (Weeks 1-2)

**Week 1: Foundation & Backend**
- [ ] 프로젝트 설정 (Git, 환경 구성)
- [ ] FastAPI 백엔드 초기화
- [ ] PDF 업로드 API 구현
- [ ] PDF 텍스트 추출 기능 (PyPDF2/pdfplumber)
- [ ] OpenRouter API 연동 및 테스트
- [ ] 요약 생성 API 구현
- [ ] 에러 처리 및 로깅

**Week 2: Frontend & Integration**
- [ ] React 프론트엔드 초기화 (Vite + Tailwind)
- [ ] 메인 페이지 UI 구현
- [ ] 드래그 앤 드롭 파일 업로드 구현
- [ ] 요약 결과 표시 UI
- [ ] 프론트엔드-백엔드 연동
- [ ] 로딩 상태 및 에러 처리 UI
- [ ] 반응형 디자인 구현
- [ ] 기본 E2E 테스트

### Phase 2: Testing & Polish (Week 3)

**Week 3: QA & Launch Prep**
- [ ] 통합 테스트 (다양한 PDF 형식)
- [ ] 성능 테스트 및 최적화
- [ ] 브라우저 호환성 테스트
- [ ] 접근성 감사 및 개선
- [ ] UI/UX 개선 (애니메이션, 피드백)
- [ ] 문서화 (README, 사용 가이드)
- [ ] 배포 설정 (Vercel, Railway)
- [ ] 프로덕션 배포

### Phase 3: Launch & Iteration (Week 4+)

**Week 4: Launch**
- [ ] 소프트 런칭 (베타 사용자)
- [ ] 에러 로그 및 성능 모니터링
- [ ] 사용자 피드백 수집
- [ ] 긴급 버그 수정

**Week 5-6: Iteration**
- [ ] 사용자 피드백 반영
- [ ] 요약 품질 개선 (프롬프트 튜닝)
- [ ] 추가 기능 구현 (다운로드, 복사 등)
- [ ] V2 기능 기획 시작

---

## 11. Risks & Mitigation

### Risk 1: AI 요약 품질
**Risk:** AI가 부정확하거나 불완전한 요약 생성
**Impact:** 높음 (핵심 기능, 사용자 신뢰)
**Probability:** 중
**Mitigation:**
- 다양한 PDF 샘플로 프롬프트 테스트 및 최적화
- 요약 길이와 구조를 명확히 프롬프트에 지정
- 사용자 피드백 수집 메커니즘 (thumbs up/down)
- 대체 AI 모델 준비 (fallback)
- 요약 품질 체크 로직 추가 (최소 길이, 형식 검증)

---

### Risk 2: PDF 텍스트 추출 실패
**Risk:** 이미지 전용 PDF, 복잡한 레이아웃, 암호화된 PDF 처리 불가
**Impact:** 중
**Probability:** 중
**Mitigation:**
- 명확한 에러 메시지 제공 ("이미지 전용 PDF는 지원하지 않습니다")
- 지원하는 PDF 형식을 FAQ에 명시
- 향후 OCR 기능 추가 고려 (V2)
- 다양한 PDF 라이브러리 테스트 (PyPDF2, pdfplumber, pymupdf)

---

### Risk 3: OpenRouter API 안정성
**Risk:** API 다운타임, rate limit, 응답 지연
**Impact:** 높음 (서비스 중단)
**Probability:** 중
**Mitigation:**
- Retry 로직 구현 (exponential backoff, 최대 3회)
- API 상태 모니터링 및 알림
- 대체 무료 모델 설정 (.env에 백업 모델)
- 캐싱 전략 (동일 PDF 재요청 시 캐시 활용, 선택적)
- 사용자에게 일시적 오류 안내 및 재시도 유도

---

### Risk 4: 파일 크기 및 처리 시간
**Risk:** 대용량 PDF (수백 페이지) 업로드 시 처리 시간 초과
**Impact:** 중
**Probability:** 중
**Mitigation:**
- 파일 크기 제한 (20MB)
- 페이지 수 제한 또는 경고 (예: 100페이지 이상 시 처리 시간 안내)
- 텍스트 길이 제한 (50,000자까지만 요약)
- 비동기 처리 및 타임아웃 설정 (15초)
- 향후 백그라운드 처리 및 이메일 전송 고려 (V2)

---

### Risk 5: 사용자 개인정보 및 보안
**Risk:** 업로드된 PDF에 민감한 정보 포함 가능
**Impact:** 높음 (프라이버시 문제)
**Probability:** 중
**Mitigation:**
- 서버에 파일 저장하지 않음 (메모리 처리 또는 즉시 삭제)
- 프라이버시 정책 명시 ("업로드된 파일은 서버에 저장되지 않습니다")
- HTTPS 필수
- 로그에 파일 내용 기록 금지
- OpenRouter API 데이터 처리 정책 확인 및 공지

---

### Risk 6: 사용자 이탈 및 낮은 재방문율
**Risk:** 1회 사용 후 재방문하지 않음
**Impact:** 중 (서비스 성장 저해)
**Probability:** 중
**Mitigation:**
- 뛰어난 첫 경험 제공 (빠른 속도, 정확한 요약)
- 북마크 유도 (브라우저 즐겨찾기 안내)
- 향후 사용자 계정 및 히스토리 기능 추가 (V2)
- 소셜 공유 기능 추가 (V2)
- SEO 최적화 및 마케팅

---

### Risk 7: 한국어 요약 품질
**Risk:** AI 모델이 한국어 요약에 약할 수 있음
**Impact:** 중
**Probability:** 중
**Mitigation:**
- 한국어 특화 프롬프트 엔지니어링
- 다양한 한국어 PDF 샘플로 테스트
- 필요 시 한국어 성능이 좋은 모델 탐색 (예: upstage/solar-pro)
- 영어 원문 + 한글 번역 요약 옵션 제공 (V2)

---

## 12. Dependencies

### Technical Dependencies
- **OpenRouter API:** 활성화된 API 키 필요
- **OpenRouter 모델 가용성:** nvidia/nemotron-nano-12b-v2-vl:free 모델 접근 가능해야 함
- **Python 3.10+:** FastAPI 및 PDF 라이브러리 호환
- **Node.js 18+:** React + Vite 빌드 환경
- **HTTPS:** 프로덕션 배포 시 SSL 인증서 필요

### Team Dependencies
- **Backend Developer:** FastAPI, PDF 처리, AI API 연동
- **Frontend Developer:** React, Tailwind CSS, 파일 업로드 UI
- **UI/UX Designer:** 와이어프레임, 디자인 시스템
- **QA Engineer:** 테스트 시나리오, 버그 리포팅

### External Dependencies
- **Hosting Provider:** Vercel (프론트엔드), Railway (백엔드)
- **Domain (Optional):** 커스텀 도메인 설정 시 도메인 등록
- **Monitoring (Optional):** Sentry, LogRocket 등 에러 모니터링 도구

---

## 13. Open Questions & Decisions Needed

### Product Questions

1. **요약 결과에 원본 페이지 번호를 포함해야 하는가?**
   - **Recommendation:** V1에서는 제외, V2에서 고려 (구현 복잡도 높음)

2. **여러 PDF를 동시에 업로드하고 비교할 수 있어야 하는가?**
   - **Recommendation:** V1에서는 단일 PDF만, V2에서 다중 업로드 고려

3. **요약 길이를 사용자가 조절할 수 있어야 하는가? (간단 요약 / 상세 요약)**
   - **Recommendation:** V1은 고정 길이 (3-5 포인트), V2에서 옵션 제공

4. **요약 히스토리를 저장하고 관리할 수 있어야 하는가?**
   - **Recommendation:** V1은 저장 없음 (프라이버시 우선), V2에서 선택적 저장 기능

5. **영어 PDF도 한글로 요약해야 하는가?**
   - **Recommendation:** 네, 영어 PDF도 한글 요약 제공 (AI 모델이 자동 번역)

### Technical Questions

6. **PDF 처리 라이브러리는 PyPDF2와 pdfplumber 중 어느 것을 사용하는가?**
   - **Recommendation:** pdfplumber (더 나은 텍스트 추출, 레이아웃 인식)

7. **React로 구현할 것인가, Vanilla JS로 구현할 것인가?**
   - **Recommendation:** React (향후 확장성, 컴포넌트 재사용성)

8. **파일 업로드는 프론트엔드에서 직접 처리할 것인가, 백엔드 API로 보낼 것인가?**
   - **Recommendation:** 프론트엔드에서 파일 선택 → 백엔드 API로 multipart/form-data 전송

9. **임시 파일 저장은 메모리 처리할 것인가, 디스크에 저장할 것인가?**
   - **Recommendation:** 메모리 처리 (작은 파일), 20MB 이상은 디스크 임시 저장 후 삭제

10. **OpenRouter 대신 다른 AI API를 사용할 계획이 있는가?**
    - **Recommendation:** V1은 OpenRouter, 향후 Upstage API, OpenAI API 등 대체 옵션 고려

### Design Questions

11. **요약 결과를 불릿 포인트로 표시할 것인가, 번호 리스트로 표시할 것인가?**
    - **Recommendation:** 불릿 포인트 (• 기호) - 순서 없는 요약이 더 자연스러움

12. **복사 기능은 전체 요약만 가능한가, 개별 포인트도 복사 가능한가?**
    - **Recommendation:** 전체 요약 복사 (간단), V2에서 개별 복사 고려

13. **다크 모드를 지원해야 하는가?**
    - **Recommendation:** V1은 라이트 모드만, V2에서 다크 모드 추가

---

## 14. Appendix

### A. Sample PDFs for Testing

**Test Categories:**
1. **Text-based PDF:** 일반 문서, 논문, 보고서
2. **Multi-column PDF:** 신문, 학술지 레이아웃
3. **Korean PDF:** 한글 교재, 한글 논문
4. **English PDF:** 영어 논문, 영어 문서
5. **Image-heavy PDF:** 다이어그램 포함 문서
6. **Large PDF:** 100+ 페이지 문서
7. **Encrypted PDF:** 암호로 보호된 문서 (에러 처리 테스트)
8. **Corrupted PDF:** 손상된 파일 (에러 처리 테스트)

### B. Sample AI Summary Output

**Input PDF:** "네이버 블로그 7 역제안 가이드" (샘플 PDF)

**Expected Summary:**
```
• 이 가이드는 블로그를 활용한 마케팅 전략 수립을 위한 역제안 시스템에 대해 설명합니다.
• 핵심 개념으로 숙박, 배달, 체험 등 다양한 카테고리별 마케팅 방법을 제시합니다.
• 3W 작성법 (수강생 사례 이야기)을 통해 실전 노하우를 공유합니다.
• 제안서 작성 시 고려사항으로 블로그 수익화, 협업 전략, 타겟 설정 등을 다룹니다.
```

### C. Error Messages Reference

| Error Type | Korean Message | Detail |
|------------|----------------|--------|
| Invalid File Type | PDF 파일만 업로드 가능합니다. | Allowed: .pdf only |
| File Too Large | 파일 크기는 20MB 이하여야 합니다. | Max: 20MB |
| Corrupted PDF | PDF 파일을 읽을 수 없습니다. | PDF parsing failed |
| Encrypted PDF | 암호로 보호된 PDF는 지원하지 않습니다. | Encryption detected |
| Image-only PDF | 이 PDF는 이미지로만 구성되어 있습니다. 텍스트 추출이 불가능합니다. | No text layer |
| Text Too Short | 문서의 텍스트가 너무 짧아 요약할 수 없습니다. (최소 100자 필요) | Extracted text < 100 chars |
| API Timeout | 요약 생성 시간 초과. 다시 시도해주세요. | API timeout > 15s |
| API Error | 일시적인 오류가 발생했습니다. 잠시 후 다시 시도해주세요. | OpenRouter API error |
| Network Error | 네트워크 연결을 확인해주세요. | Connection failed |
| Server Error | 서버 오류가 발생했습니다. | Internal server error |

### D. Technical Stack Summary

**Recommended Stack:**
- **Frontend:** React + Vite + Tailwind CSS + Axios + react-dropzone
- **Backend:** FastAPI + pdfplumber + python-dotenv + requests
- **AI:** OpenRouter API (nvidia/nemotron-nano-12b-v2-vl:free)
- **Hosting:** Vercel (Frontend) + Railway (Backend)
- **Version Control:** Git + GitHub

### E. Performance Benchmarks

**Target Metrics:**
- PDF Upload: < 2s (5MB file)
- Text Extraction: < 5s (10 pages)
- AI Summarization: < 10s (95th percentile)
- Total Time: < 15s (upload to summary display)
- Page Load: < 2s (initial load)

**Test Environment:**
- Network: 50 Mbps
- Device: Desktop, Chrome browser
- PDF: 10-page text-based document (2MB)

---

## 15. Success Criteria Summary

### Launch Criteria (V1 출시 전 필수 달성)
- [ ] PDF 업로드 및 텍스트 추출 성공률 95%+
- [ ] AI 요약 생성 성공률 90%+
- [ ] 평균 요약 시간 < 10초
- [ ] 모든 주요 에러 시나리오 처리 완료
- [ ] 모바일, 태블릿, 데스크톱 반응형 디자인 완료
- [ ] 접근성 감사 통과 (WCAG 2.1 AA)
- [ ] 크로스 브라우저 테스트 완료
- [ ] 프로덕션 배포 및 모니터링 설정 완료

### Post-Launch Success Metrics (3개월 후)
- [ ] 일일 활성 사용자 (DAU) 100+
- [ ] 사용자 재방문율 (7일) 40%+
- [ ] 요약 품질 만족도 4.0+/5.0
- [ ] API 에러율 < 5%
- [ ] 평균 응답 시간 < 10초 유지
- [ ] 사용자 피드백 기반 개선 사항 3개 이상 반영

---

## Document Approval

**Approvers:**
- [ ] Product Owner
- [ ] Engineering Lead (Backend)
- [ ] Engineering Lead (Frontend)
- [ ] UI/UX Designer
- [ ] QA Lead

**Sign-off Date:** _________________

---

## Next Steps

1. PRD 검토 및 이해관계자 승인
2. 기술 설계 문서 작성 (상세 API 스펙, DB 스키마 등)
3. 프로젝트 관리 보드 설정 (Jira, Trello, GitHub Projects)
4. Week 1 스프린트 계획 수립
5. 팀 역할 및 책임 할당
6. 개발 환경 설정 (GitHub repo, .env 설정 등)

---

## Document Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-02-09 | Product Team | Initial draft |

---

## References

- **OpenRouter API Docs:** https://openrouter.ai/docs
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **pdfplumber Docs:** https://github.com/jsvine/pdfplumber
- **React Docs:** https://react.dev/
- **Tailwind CSS Docs:** https://tailwindcss.com/
- **WCAG 2.1 Guidelines:** https://www.w3.org/WAI/WCAG21/quickref/
