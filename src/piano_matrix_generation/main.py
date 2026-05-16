"""FastAPI entrypoint for serving generated matrix scores (MVP stub)."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from piano_matrix_generation.schemas import MatrixScore

app = FastAPI(
    title="Piano Matrix Generation API",
    description="Serves piano matrix scores and metadata for the piano-matrix-notation renderer.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get(
    "/scores",
    response_model=list[MatrixScore],
    response_model_by_alias=True,
)
def list_scores() -> list[MatrixScore]:
    """Placeholder: future implementation will return persisted or generated scores."""
    return []


def run() -> None:
    import uvicorn

    uvicorn.run(
        "piano_matrix_generation.main:app",
        host="127.0.0.1",
        port=8765,
        reload=True,
    )


if __name__ == "__main__":
    run()
