# Code, dependencies and media rights

AGU Basketball includes the local review code and selected analysis modules
by AGU contributors. They are distributed under the MIT license in LICENSE.
The bundled Skill instructions and synthetic test generators are included in
the same distribution. No recorded match, extracted image, annotation set,
model weight, dependency binary or hosted service is supplied.

The portable source ZIP contains a versioned dependency inventory
(`sbom.cdx.json`) and a pinned installation file (`requirements.txt`).
The source checkout locks dependencies in `uv.lock`. Dependencies remain
under their own terms. The following are installed separately.

| Component | Purpose | Upstream terms |
| --- | --- | --- |
| MCP Python SDK | stdio tools | MIT |
| PyAV | video and audio processing | BSD-3-Clause |
| Pillow | evidence previews | MIT-CMU |
| Pydantic and pydantic-settings | validation and configuration | MIT |
| HTTPX | optional operator client | BSD-3-Clause |
| OpenCV and RapidOCR ONNX Runtime | optional scoreboard recognition | Apache-2.0 for the libraries |

Review codec libraries including FFmpeg and any OCR models separately before
redistributing their binaries. No rights to third-party footage, voices,
identities or other matches are granted by this repository. Use only material
you have permission to process and share. Keep all media, reports, access
details and consent records outside the source tree. Synthetic examples
illustrate the software workflow and carry no real-game accuracy claim.
