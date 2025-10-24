from fastapi import FastAPI
import uvicorn
from app.api.v1.users import users_router
from app.database import init_db

app = FastAPI()
app.include_router(users_router, prefix="/api/users", tags=["Users"])


def main():
    init_db()
    uvicorn.run(app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
