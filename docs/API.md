# API

Backend 개발 서버 포트는 `8010`입니다. 전체 API 목록과 요청/응답 형식은 실행 중인 서버의 `http://localhost:8010/docs`에서 확인합니다.

## 삭제된 API (2026-12-08)

자산 관리, 통계/리포트, 엑셀 관리, 업체연락처 기능을 삭제했습니다. 아래 API는 더 이상 제공하지 않습니다.

- `/assets` 및 하위 경로 (목록, 상세, 등록, 수정, 폐기, 삭제, 이력, 엑셀 내보내기/가져오기, 사양 이미지, OCR)
- `/categories`, `/departments`
- `/stats/summary`, `/stats/by-category`, `/stats/by-department`, `/stats/monthly`
- `/vendor-contacts` 및 하위 경로

DB 테이블(`assets`, `asset_history`, `categories`, `departments`, `vendor_contacts`)은 마이그레이션 `20261208_0051`에서 삭제합니다. 이 마이그레이션은 데이터를 영구 삭제하므로 실행 전에 DB 백업을 확보하고 복구를 확인해야 합니다. 되돌리기(downgrade)는 지원하지 않으며, 복구는 백업으로만 할 수 있습니다.

## 로컬 개발 DB 검증 절차

운영 NAS DB가 아닌 로컬 개발 PostgreSQL에서만 실행합니다.

```powershell
cd backend
pip install -r requirements.txt
python -m compileall app
alembic upgrade head
uvicorn app.main:app --reload --port 8010
```

확인 URL:

- http://localhost:8010/health
- http://localhost:8010/health/db
- http://localhost:8010/docs

## 운영 원칙

- 기존 서버, 기존 서비스, 기존 SCM, 기존 MySQL은 건드리지 않습니다.
- 포트 `80`, `8080`은 사용하지 않습니다.

## Frontend 연동 기준

React frontend는 접속한 브라우저 주소의 호스트와 포트 `8010`으로 Backend API를 호출합니다.

로컬 개발 CORS 허용 origin:

- `http://127.0.0.1:5173`
- `http://localhost:5173`

Backend가 꺼져 있거나 PostgreSQL이 준비되지 않아 API가 `503`을 반환해도 화면 전체가 깨지지 않고 오류 메시지를 표시합니다.
