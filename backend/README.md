# Backend

FastAPI 기반 자산관리 백엔드 기본 구조입니다. 현재 상태 확인 API, PostgreSQL 연결 확인 구조, SQLAlchemy 모델, Alembic 마이그레이션 준비 구조를 포함합니다.

## DB 모델

SQLAlchemy 모델은 `app/models`에 있습니다. DB 설계 상세는 `../docs/DB_SCHEMA.md`를 참고하세요.

자산 관리(`assets`, `asset_history`, `categories`, `departments`)와 업체연락처(`vendor_contacts`) 테이블은 2026-12-08에 기능과 함께 삭제했습니다. 테이블 삭제는 마이그레이션 `20261208_0051`이 수행하며, 데이터가 영구 삭제되므로 실행 전에 백업을 확보해야 합니다. downgrade는 지원하지 않습니다.

## 마이그레이션

Alembic은 `backend` 폴더 기준으로 실행합니다. DB URL은 환경변수 또는 `.env`의 `DATABASE_URL`을 `app.core.config.settings`가 읽는 구조입니다. 실제 비밀번호는 코드와 `alembic.ini`에 넣지 않습니다.

FastAPI 앱 시작 시 `Base.metadata.create_all()` 또는 `alembic upgrade head`를 자동 실행하지 않습니다. 마이그레이션은 개발자가 명령어로 수동 실행합니다.

로컬 개발 DB 예시:

```powershell
cd backend
$env:DATABASE_URL="postgresql+psycopg://postgres:YOUR_LOCAL_PASSWORD@127.0.0.1:5432/asset_manager_dev"
```

Linux/macOS:

```bash
cd backend
export DATABASE_URL="postgresql+psycopg://postgres:YOUR_LOCAL_PASSWORD@127.0.0.1:5432/asset_manager_dev"
```

Windows 로컬 PostgreSQL 17 기준 전체 설정 절차는 `../docs/LOCAL_DB_SETUP.md`를 참고하세요.

Backend 문법 검증:

```powershell
cd backend
python -m compileall app
```

Alembic 도움말 확인:

```powershell
cd backend
alembic --help
```

Alembic 현재 상태 확인:

```powershell
cd backend
alembic current
```

마이그레이션 생성 예시:

```powershell
cd backend
alembic revision --autogenerate -m "create asset tables"
```

마이그레이션 적용 예시:

```powershell
cd backend
alembic upgrade head
```

로컬 개발 DB에 테이블이 생성되었는지 확인하는 예시:

```powershell
cd backend
alembic current
```

주의:

- `alembic upgrade head`는 로컬 개발 DB에서만 실행하세요.
- 실제 NAS 운영 DB에는 아직 실행하지 마세요.
- 운영 DB 반영은 별도 배포 단계에서 백업 후 진행해야 합니다.
- 기존 SCM MySQL에는 접속하지 않습니다.

## 개발 실행

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

Linux/macOS:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

## NAS 직접 실행 기준

운영 NAS에서는 Docker를 사용하지 않고 Python venv와 uvicorn으로 직접 실행합니다.

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

운영 환경변수는 `backend/.env` 또는 `deploy/.env`에 작성하되 Git에는 포함하지 않습니다. 운영 DB는 기존 SCM MySQL이 아닌 신규 자산관리 전용 PostgreSQL 또는 전용 DB만 사용합니다.

## 로컬 개발 CORS

FastAPI는 로컬 frontend 개발 서버에서 API를 호출할 수 있도록 제한된 origin만 허용합니다.

허용 origin:

- `http://127.0.0.1:5173`
- `http://localhost:5173`

`allow_credentials=True`, `allow_methods=["*"]`, `allow_headers=["*"]`를 사용합니다. 운영 환경에서 무분별한 전체 origin `"*"` 허용으로 고정하지 않습니다. CORS 설정 변경 후에는 backend 개발 서버를 재시작하거나 `--reload`가 반영되었는지 확인하세요.

## 확인 URL

- http://localhost:8010/health
- http://localhost:8010/health/db
- http://localhost:8010/docs

`/health/db`는 PostgreSQL 연결 실패 시에도 앱을 종료하지 않고 오류 상태를 JSON으로 반환합니다.

## 포트 기준

- Backend 개발 서버: `8001`
- Backend 배포 외부 포트: `8010`
- 포트 `80`, `8080`은 SCM 또는 NAS 내부 서비스와 충돌할 수 있으므로 사용하지 않습니다.
