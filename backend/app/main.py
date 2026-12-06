from fastapi import FastAPI

app = FastAPI(
    title="REST API Security Testing Framework",
    version="0.1.0",
    description="Automated, specification-driven security testing for authorised REST APIs.",
)


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "service": "framework-backend"}