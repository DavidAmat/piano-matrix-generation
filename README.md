# piano-matrix-generation

Python tooling to **generate** piano matrix scores (binary onset matrices plus metadata) and **expose them over HTTP** via FastAPI. The goal is to replace hard-coded example data in the separate **piano-matrix-notation** renderer with payloads produced here—title, tempo, `timeStepSeconds`, row labels, optional lyrics/key signature, and the `matrix` itself—without coupling the two repositories at import time.

## Piano Matrix Score

This project introduces a piano notation system based on binary matrices instead of traditional sheet music. Since piano music is naturally played with two hands, the notation is conceptually divided into two independent matrices, one for the left hand and one for the right hand. Each matrix represents the notes that a hand can play over time. Rows correspond to piano notes and columns correspond to discrete time frames. Every cell contains either a 1 or a 0: a value of 1 indicates that a note starts (onset) at that time frame, while 0 indicates that no note starts. In this first MVP, we simplify the representation by using a matrix with 12 rows, representing the twelve semitones of a single octave (including both white and black keys). The long-term objective is to scale this approach so that each hand has a matrix with as many rows as keys on a grand piano (88 keys), allowing the entire keyboard range to be represented.

An important simplification of this notation is that, at this stage, the matrix only stores note onsets and does not explicitly encode note sustain information. In other words, the notation captures when notes begin rather than how long keys remain pressed. Future iterations may incorporate sustain or duration mechanisms, but the current MVP focuses on a simpler event representation that is easier to generate, manipulate, and visualize. Multiple 1s in the same column are allowed and represent several notes starting simultaneously, making chords and polyphonic passages naturally representable.

Time in the matrix is discretized into equally spaced time frames, whose duration is controlled by a parameter called `time_step`. For example, a `time_step = 0.5` means that each column represents 0.5 seconds. The temporal meaning of these columns depends on the chosen musical tempo, expressed in beats per minute (BPM). BPM defines the duration of a beat in seconds (`beat_duration = 60 / BPM`). The relationship between `time_step` and BPM determines the rhythmic resolution of the notation. For example, with tempo = 60 BPM, one beat lasts one second. If `time_step = 0.5`, then each matrix column spans half a beat, meaning two columns correspond to one beat. Smaller time steps provide finer rhythmic precision, while larger time steps intentionally simplify fast passages by aggregating events into coarser temporal units. This discretized representation is a deliberate design choice intended to simplify piano covers and reduce rhythmic complexity while preserving the temporal ordering of musical events.

## Alignment with `piano-matrix-notation`

The TypeScript type `MatrixScore` (see `piano-matrix-notation`) expects JSON fields:

| Field | Notes |
| --- | --- |
| `title` | Optional string |
| `tempoBpm` | Number |
| `timeStepSeconds` | Seconds per matrix column |
| `rows` | Array of note names (`Do`, `Do#`, …) defining row order |
| `matrix` | `number[][]` — rows × time steps, values `0` or `1` for onsets |
| `lyrics` | Optional; one string per column (empty string = no lyric) |
| `keySignature` | Optional; VexFlow-style key (e.g. `"E"`, `"Bb"`) |

This repo’s Pydantic model mirrors those names (camelCase in JSON) so responses can be consumed directly by the frontend.

## Requirements

- [pyenv](https://github.com/pyenv/pyenv) with Python **3.12.13** installed (`pyenv install 3.12.13` if needed).
- [uv](https://docs.astral.sh/uv/) for environments and dependency locking.

The repo pins the interpreter via `.python-version` (`3.12.13`).

## Setup

```bash
cd piano-matrix-generation
pyenv local 3.12.13   # optional if .python-version is already present
uv sync
```

That creates `.venv/` and installs FastAPI, Uvicorn, JupyterLab, ipywidgets, and ipykernel.

### Jupyter kernel `kr_piano_generation`

Register a kernel that uses this project’s interpreter:

```bash
uv run python -m ipykernel install --user --name kr_piano_generation --display-name kr_piano_generation
```

Launch JupyterLab:

```bash
uv run jupyter lab
```

Then pick the **kr_piano_generation** kernel for notebooks under `notebooks/` (add your own; the folder is optional).

## Run the API (stub)

The MVP exposes placeholder endpoints; generation/storage will be added later.

```bash
uv run serve-matrix-api
# or:
uv run uvicorn piano_matrix_generation.main:app --reload --host 127.0.0.1 --port 8765
```

- `GET /health` — liveness
- `GET /scores` — currently returns `[]`; intended to list generated scores for the renderer

Interactive docs: `http://127.0.0.1:8765/docs`

## Layout

- `src/piano_matrix_generation/` — package code (`schemas.py`, `main.py`)
- `pyproject.toml` — project metadata and uv-managed dependencies
- `.python-version` — pyenv-local interpreter
