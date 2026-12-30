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

## 使用真实素材前的检查 · Before using recordings

1. 记录素材来源、权利人、获准用途、接收方和保留期限。分别核对画面、声音、场内音乐、肖像和身份资料。涉及未成年人时，确认适用的监护人许可和球队或场馆要求。
2. 分别核对本机处理、发送给模型、私有草稿同步、报告分享和公开展示的权限。检查客户端的数据传输与保留设置。权限不明确时，使用合成演示。
3. 只把获准处理的文件放进素材目录。文件名、备注、身份映射、录制时间和摘要也可能关联到个人。将原片、证据片段、账本、报告和授权记录留在私有目录。
4. 到期或权限变更时，检查本机状态目录、备份、客户端历史和网关副本，按约定处理。卸载插件只解除注册，不清除这些副本。

Check recording, voice, identity and music permissions for each planned use.
Confirm any applicable participant, guardian, team or venue permissions.
Local review, model access, private sync and redistribution have different
audiences. Use synthetic material if permissions are unclear. Include backups,
client history and any gateway copies in retention and deletion decisions.
