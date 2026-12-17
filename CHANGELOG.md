# Changelog

이 워크샵의 주요 변경 이력. 형식은 [Keep a Changelog](https://keepachangelog.com/) 기반. 시리즈 공통 표준은 제작자 내부 문서 `workshop-series-standard`를 따른다.

## [2026-12-17] — 전체 재검토 반영

### Fixed (수정)

- npm 설치 요구 버전: Node.js 18 이상 (11-14의 "22 이상"은 잘못된 정정)
- 권한 모드 이름: Edit automatically → Accept edits(모든 환경 같음). 자동으로 지우기도 된다는 점을 강조, 최신 터미널·VS Code는 Auto로 시작
- 컴퓨터 제어: Team·Enterprise는 공개 베타. 개인 플랜 데이터 보관 기간(켜면 5년, 끄면 30일). 대화 공유 기능, 웹 검색 조건 반영
- Part 8: 바탕화면 이동을 절대 경로로 바꾸고 이동·생성 확인 추가
- Part 9: 설치 실패와 PATH 누락을 구분하는 진단 순서. 폴더 전체 소유권 변경(`chown -R`)·실행 정책 변경 안내 삭제
- Part 10: Claude Code 패널을 명령 팔레트로 열기 (아이콘 위치에 기대지 않음)
- Part 11: 빈 폴더 확인, 기존 파일 덮어쓰기 금지, 결과 내용까지 성공 기준에 포함
- Part 2 퀴즈 2(예약과 규칙 저장을 구분), Part 5 재료 분류, Part 9 퀴즈 2 전제 정정
- "토큰 = 비용"을 "사용량"으로 정정 (구독은 한도, API는 과금). 근거 없는 "절반 수준까지" 삭제

### Changed (변경)

- 튜터 규칙: 퀴즈 전 결과 확인, 답을 기다린 뒤 피드백, 건너뛰기는 요약 후 멈춤, 실습은 새 대화에서, 개인정보·인증 정보 가리기
- Part 4는 설정 화면 확인, Part 7은 두 응답의 길이 비교로 실습 교체
- 파트 묶음 이름에서 번호를 빼 파트 번호와 구분. Lv.2 안내는 부록 C로 모으고 필수 약 81분 + 선택 약 90분으로 표기

### Added (추가)

- `scripts/check_lv1.py` — 파트 순서, 퀴즈 정답, 진도표, 소요 시간 검사
- LICENSE: 실습용 복사·수정과 팀 안에서의 전달을 허용한다고 명시

## [2026-11-14] — 공식 문서 대조 반영

### Fixed (수정)

- 데이터 정책: 개인 플랜(Pro/Max/Ultra)은 설정이 켜져 있으면 학습에 쓰이고, Team/Enterprise/API는 기본 미사용으로 정정 (Part 4 본문·퀴즈 1·요약표·README)
- 권한 모드 이름: Ask permissions → Manual, Auto accept edits → Edit automatically(데스크톱 앱: Accept edits), Auto 모드 추가. "4단계" → "5가지" (Part 2·11·용어집·README)
- 모델 세대: 4.x → 5.x + Fable, Haiku 컨텍스트 약 1M (2026-11 기준)
- `/recap`은 현재 세션 한 줄 요약(이전 대화 이어가기는 `/resume`), `/cost` → `/usage`(별칭 `/cost`)
- npm 설치: Node.js 22+ 필요, 자동 업데이트 됨 (Part 9 표·퀴즈 1 해설·README)
- `command not found`: 새 터미널로 안 되면 `~/.local/bin`을 PATH에 추가 (Part 9 표·퀴즈 2·README)
- 웹 앱(`claude.ai/code`)에서 새로 시작한 세션은 GitHub 저장소 기반 클라우드 세션이라 내 PC 폴더를 직접 다루지 못함 ("기능은 동일" 삭제)
- Windows 설치 실패 시 대안을 WinGet으로 정정 (데스크톱 앱 설치 파일은 터미널 명령과 별개)
- Part 3 퀴즈 1번의 비교 대상을 Chat으로 좁힘 (해설과 모순 해소), 데스크톱 앱 탭 설명에 통합 화면 단서 추가
- Cowork 실행 환경: 데스크톱(macOS/Windows, Linux 베타)·웹·모바일. 데스크톱 앱 Linux 베타 표기
- 플랜 이름: Teams → Team, Ultra 추가
- 모델·슬래시 명령어 변동 정보 박스의 최종 확인일을 2026-11-14로 갱신

### Changed (변경)

- README 시리즈 위치 표기를 로드맵 기준(Lv.1~Lv.4 + 선택 분기)으로 추가
- 미확인 주장 재확인(공식 문서 1차 출처): 컴퓨터 제어 플랜에 Ultra 추가, Team·Enterprise 기능을 가격표 표기로 교체("데이터 격리"·"전용 인스턴스" 삭제), 실행 정책 오류는 npm 설치 한정으로 정정, 시작 화면·종료 방법(`/exit`·Ctrl+D 두 번), 문서·다운로드 주소를 정식 주소로, Antigravity는 '그 밖의 VS Code 기반 IDE'로 완화
- 설치 권한 오류 대처: 설치 스크립트를 `sudo`로 돌리는 안내를 빼고 설치 폴더 소유권 수정으로 변경. Chat 메모리 설명 정정 (세션 내에서만 → 메모리 기능)

## [2026-06-14] — 9+ 품질 개선

### Added (추가)

- 모든 파트 EXECUTE에 `✅ 이렇게 되면 성공` 성공 기준(P1)
- 각 파트 QUIZ에 적용형(시나리오) 문항 + 오답 이유 해설(P3)
- 모델·설치 등 버전 의존 정보용 변동 정보 박스(P2, Part 2·9)
- 세션 내 진도 추적·적응형 건너뛰기·오답 remediation 규칙(P4, 앱 환경에 맞게 적응)
- README 제작자 푸터, `LICENSE`(All rights reserved, 개인 학습 이용 허용), `.markdownlint.jsonc`

### Changed (변경)

- 매체 일관성: Claude Code 전용 기능(슬래시 명령·Plan Mode·패널)에 "Lv.2에서 실습" 라벨 부착
- Part 2 중복 설득 표를 핵심으로 통합(정보 손실 없이 슬림화)
- macOS/Windows 경로·단축키 병기 보강
- 무출처 정량 주장에 "사례 기준" 라벨, 사내 표현을 "조직의 IT 정책에 따라"로 중립화

### Fixed (수정)

- 모델 컨텍스트표 갱신(Opus 4.8/Sonnet 4.6 1M, Haiku 4.5 200K) + 가격 "약 5배"
- 데이터 정책 단정을 "공식 정책 확인" 완충으로
- npm 설치를 "Deprecated" → "정상 지원이나 네이티브 권장"으로 정정
- 앱에서 작동하지 않던 Part 3·4 EXECUTE를 앱에서 되는 과업으로 재정의
