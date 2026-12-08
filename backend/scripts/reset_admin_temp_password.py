"""관리자 로그인 계정에 임시 비밀번호를 설정한다.

사용법 (backend 폴더에서):
    python scripts/reset_admin_temp_password.py            # 관리자 계정 목록만 표시
    python scripts/reset_admin_temp_password.py <아이디>   # 해당 관리자에게 임시 비밀번호 설정

임시 비밀번호는 무작위로 만들어 이 터미널에 한 번만 표시한다. 파일이나 로그에는 남기지 않는다.
로그인한 뒤 사용자 관리 화면에서 원하는 비밀번호로 바꿔 쓴다.
"""
import secrets
import string
import sys
from pathlib import Path

from sqlalchemy import select


BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.core.auth import hash_password, verify_password  # noqa: E402
from app.db.database import SessionLocal  # noqa: E402
from app.models.user import User  # noqa: E402


ALPHABET = string.ascii_letters + string.digits
TEMP_PASSWORD_LENGTH = 14


def make_temp_password() -> str:
    while True:
        value = "".join(secrets.choice(ALPHABET) for _ in range(TEMP_PASSWORD_LENGTH))
        if any(c.islower() for c in value) and any(c.isupper() for c in value) and any(c.isdigit() for c in value):
            return value


def list_admins() -> int:
    with SessionLocal() as db:
        admins = db.scalars(select(User).where(User.role == "admin").order_by(User.id)).all()
    if not admins:
        print("관리자 계정이 없습니다. scripts/create_admin_user.py로 새로 만드세요.")
        return 1
    print("관리자 계정 목록:")
    for user in admins:
        state = "활성" if user.is_active else "비활성"
        print(f"  - {user.username} ({user.name}, {state})")
    print("\n임시 비밀번호 설정: python scripts/reset_admin_temp_password.py <아이디>")
    return 0


def reset(username: str) -> int:
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.username == username))
        if user is None:
            print(f"'{username}' 계정을 찾을 수 없습니다.")
            return 1
        if user.role != "admin":
            print(f"'{username}'은 관리자 계정이 아닙니다. 변경하지 않았습니다.")
            return 1

        answer = input(f"'{user.username}' ({user.name}) 계정의 비밀번호를 임시 비밀번호로 바꿉니다. 계속할까요? [y/N] ")
        if answer.strip().lower() != "y":
            print("취소했습니다. 변경하지 않았습니다.")
            return 1

        temp_password = make_temp_password()
        user.password_hash = hash_password(temp_password)
        db.commit()
        db.refresh(user)
        if not verify_password(temp_password, user.password_hash):
            print("저장 후 확인에 실패했습니다. 다시 실행해 주세요.")
            return 1
        inactive = not user.is_active

    print("\n임시 비밀번호가 설정되었습니다. 아래 값은 지금 한 번만 표시됩니다.")
    print(f"  아이디: {username}")
    print(f"  임시 비밀번호: {temp_password}")
    print("로그인한 뒤 사용자 관리 화면에서 새 비밀번호로 바꿔 주세요.")
    if inactive:
        print("주의: 이 계정은 비활성 상태라 이대로는 로그인할 수 없습니다.")
    return 0


def main() -> int:
    if len(sys.argv) < 2:
        return list_admins()
    return reset(sys.argv[1].strip())


if __name__ == "__main__":
    raise SystemExit(main())
