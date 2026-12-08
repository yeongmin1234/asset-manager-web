# Local DB Setup

> 자산 관리, 통계/리포트, 엑셀 관리, 업체연락처 기능은 2026-12-08에 삭제했습니다. 관련 테이블(`assets`, `asset_history`, `categories`, `departments`, `vendor_contacts`)은 마이그레이션 `20261208_0051`에서 삭제하며, 실행 전 백업이 필요합니다. 이 문서의 해당 테이블 설명은 과거 기록입니다.

이 문서는 5-9단계 로컬 PostgreSQL 개발 DB 연결, Alembic migration, seed 데이터 등록, 실제 API CRUD 검증 절차입니다. 운영 NAS DB, 기존 서버/서비스, SCM MySQL에는 접속하지 않습니다. 포트 `80`, `8080`은 사용하지 않습니다.

## 1. PostgreSQL 설치 확인

PowerShell에서 PostgreSQL 17 클라이언트를 확인합니다.

```powershell
"C:\Program Files\PostgreSQL\17\bin\psql.exe" --version
```

## 2. DB 접속 확인

개발용 DB `asset_manager_dev`에 접속합니다.

```powershell
"C:\Program Files\PostgreSQL\17\bin\psql.exe" -U postgres -d asset_manager_dev
```

접속 후 테이블 확인은 migration 적용 뒤에 실행합니다.

```sql
\dt
SELECT id, name, sort_order, is_active FROM categories ORDER BY sort_order, id;
SELECT id, name, sort_order, is_active FROM departments ORDER BY sort_order, id;
```

## 3. backend/.env 생성

실제 비밀번호가 들어가는 `backend/.env`는 GitHub에 올리지 않습니다. `backend/.env.example`을 참고해 로컬 PC에서만 `backend/.env`를 직접 만듭니다.

```env
APP_ENV=development
DATABASE_URL=postgresql+psycopg://postgres:YOUR_LOCAL_PASSWORD@127.0.0.1:5432/asset_manager_dev
```

`YOUR_LOCAL_PASSWORD`에는 로컬 PostgreSQL `postgres` 계정 비밀번호를 넣습니다. 문서나 코드에는 실제 비밀번호를 저장하지 않습니다.

현재 backend 의존성은 `psycopg[binary]`를 사용하므로 URL 드라이버는 `postgresql+psycopg`를 기준으로 합니다. `psycopg2`는 추가하지 않습니다.

## 3-1. 실제 실행 순서

1. 사용자가 직접 `backend/.env`를 생성합니다.
2. backend 가상환경을 활성화합니다.
3. `pip install -r requirements.txt`를 실행합니다.
4. `python -m compileall app`로 Python 문법을 확인합니다.
5. `alembic upgrade head`로 migration을 적용합니다.
6. `uvicorn app.main:app --reload --host 127.0.0.1 --port 8010`로 backend를 실행합니다.
7. `cd frontend` 후 `npm run dev`로 frontend를 실행합니다.
8. 브라우저에서 실제 화면과 API 동작을 검증합니다.

## 4. Alembic Migration 실행

Alembic은 `backend` 폴더 기준으로 실행합니다. `backend/alembic/env.py`가 `app.core.config.settings.database_url`을 읽으므로 backend와 같은 `DATABASE_URL`을 사용합니다.

실행 전 체크리스트:

- `backend/.env`를 사용자가 직접 만들었고 Git에 올리지 않습니다.
- `DATABASE_URL`이 `postgresql+psycopg://postgres:YOUR_LOCAL_PASSWORD@127.0.0.1:5432/asset_manager_dev` 형식입니다.
- 실제 비밀번호를 문서나 코드에 기록하지 않았습니다.
- PostgreSQL 17 서비스가 실행 중입니다.
- `asset_manager_dev` DB가 존재합니다.
- backend 가상환경이 활성화되어 있고 `pip install -r requirements.txt`가 완료되었습니다.
- 운영 NAS DB, 기존 SCM MySQL, 기존 서버에는 접속하지 않습니다.

```powershell
cd backend
.venv\Scripts\activate
alembic upgrade head
alembic current
```

## 5. Seed 데이터 등록

기본 categories/departments 후보는 개발자가 직접 명령을 실행할 때만 등록됩니다. 앱 시작이나 migration 중 자동 실행되지 않습니다.

실행 전 체크리스트:

- `alembic upgrade head`가 로컬 `asset_manager_dev`에 성공했습니다.
- `APP_ENV=development`입니다.
- `APP_ENV=production`이 아닌 상태임을 확인했습니다.
- seed 대상은 기본 categories/departments 후보뿐입니다.
- 같은 이름이 이미 있으면 중복 insert하지 않는 구조입니다.
- 운영 NAS DB나 기존 SCM MySQL에 연결하지 않습니다.
- `DROP`, `TRUNCATE` 등 실제 데이터를 삭제하는 명령을 사용하지 않습니다.

```powershell
cd backend
.venv\Scripts\activate
```

seed 명령(`app.db.seed`)은 자산 기능 삭제와 함께 없어졌습니다.

## 6. Backend 실행

```powershell
cd backend
.venv\Scripts\activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8010
```

확인 URL:

- http://127.0.0.1:8010/health
- http://127.0.0.1:8010/docs

로컬 개발 CORS 허용 origin:

- `http://127.0.0.1:5173`
- `http://localhost:5173`

브라우저 Console에서 CORS 오류가 보이면 backend 개발 서버가 최신 코드로 재시작되었는지 확인합니다.

## 7. Frontend 실행

```powershell
cd frontend
npm run dev
```

확인 URL:

- http://127.0.0.1:5173/

Frontend 화면에서 다음 API 호출이 CORS 오류 없이 완료되는지 확인합니다.

- `GET /health`
- `GET /health/db`

## 8. 실제 API 검증 흐름

자산 API(`/assets`, `/categories`, `/departments`, `/stats`)는 2026-12-08에 삭제했습니다. 남아 있는 API 목록은 `http://127.0.0.1:8010/docs`에서 확인합니다.

## 9. 검증 명령어 모음

Backend:

```powershell
cd backend
python -m compileall app
alembic upgrade head
uvicorn app.main:app --reload --host 127.0.0.1 --port 8010
```

Frontend:

```powershell
cd frontend
npm run build
npm run dev
```

## 10. 금지 사항

- 실제 `backend/.env`를 생성하거나 커밋하지 않습니다.
- 실제 DB 비밀번호를 코드/문서에 고정하지 않습니다.
- 운영 NAS DB에 접속하지 않습니다.
- 기존 서버/서비스/SCM/MySQL을 건드리지 않습니다.
- 기존 SCM MySQL에 연결하지 않습니다.
- 포트 `80`, `8080`을 사용하지 않습니다.
- Docker/NAS 배포를 진행하지 않습니다.
- 실제 DB 데이터를 삭제하지 않습니다.
- 기본 흐름에 `DROP DATABASE`, `DROP TABLE`, `TRUNCATE`를 사용하지 않습니다.
