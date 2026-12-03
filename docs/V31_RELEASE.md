# PrimeGuard V3.1 — Mathematical Laboratory

## Scope
Ferma, Solovey–Strassen, Miller–Rabin; decimal strings for large integers; actual Python calculations; exact 64-bit reference; Carmichael experiment; repeatable benchmark and exports. RSA is outside the user-facing project scope.

## Changes
- Standalone responsive /lab/ client runs with FastAPI without npm; original React and Streamlit clients are retained.
- Miller–Rabin residues and Jacobi transformations are selectable from the real recorded round. No additional random draw is performed.
- Jacobi sign changes use the mod 8 supplementary law and mod 4 quadratic reciprocity. The visible trace is bounded at 32 transformations; the complete calculation is performed.
- The API accepts round logs of up to 16384 characters so a 2048-digit number can be represented in repeated expressions. The number input itself remains capped at 2048 digits.
- Local math/API/static regression suite: 134 passed, 4 Streamlit UI tests skipped (dependency unavailable). Chromium smoke test used real FastAPI TestClient through a bridge; React production build, Streamlit UI, real HTTP browser integration and FPS profiling were not locally verified. The release workflow is intended to test real HTTP with Chromium and the full Python dependencies. Do not treat CI as passed until GitHub reports success.

## Run
```powershell
python -m pip install -r requirements-lab.txt
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/lab/ . Alternative: powershell -ExecutionPolicy Bypass -File .\start_lab.ps1.

The error bounds for Solovey–Strassen and Miller–Rabin are conditional upper bounds for an odd composite under independent uniform random bases, not posterior probabilities. Fermat has no universal bound. This is an educational laboratory, not a production cryptographic key generator.
