from fastapi import FastAPI

app = FastAPI(title="earthquake_frequency_analysis")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
