# FiveM Development Skills

English | [Tiếng Việt](#tiếng-việt)

## English

A skill bundle for AI agents and developers working with FiveM resources: analysis, debugging, optimization, refactoring, deobfuscation, and framework migration. It supports **Qbox (`qbx_core`)**, **ESX Legacy (`es_extended`)**, and **QBCore (`qb-core`)**.

The knowledge is organized into modular `SKILL.md` files, with Python validation scripts and agent test scenarios.

### Structure

```text
fivem-development-skills/
├── SKILL.md                  # Main router and invariant rules
├── README.md                 # This bilingual documentation
├── core/                     # FiveM fundamentals, Lua, manifests, events, exports, debugging
├── frameworks/               # Qbox, ESX, and QBCore-specific knowledge
├── integrations/             # ox_lib, ox_inventory, oxmysql, targeting, voice, appearance
├── development/              # Resource, UI/NUI, database, performance, security, compatibility
├── reverse-engineering/      # Lua deobfuscation, reconstruction, refactoring, behavior preservation
├── migration/                # Framework detection and migration guides
├── workflows/                # Analyze, create, fix, refactor, and migrate workflows
├── references/               # APIs, common errors, compatibility, and official documentation
├── scripts/                  # Detection, validation, and single-file skill generation
└── tests/                    # 14 agent test scenarios
```

### How to Use

1. **Read the router first:** [`SKILL.md`](SKILL.md) is the entry point. It contains the invariant rules and workflow map.
2. **Select a workflow:**
   - Analyze an unknown resource → `workflows/analyze-resource/SKILL.md`
   - Create a resource → `workflows/create-resource/SKILL.md`
   - Fix a bug → `workflows/fix-resource/SKILL.md` + `core/debugging/SKILL.md`
   - Refactor or deobfuscate → `workflows/refactor-resource/SKILL.md` + `reverse-engineering/`
   - Migrate frameworks → `workflows/migrate-resource/SKILL.md` + `migration/`
3. **Load only relevant modules:** framework modules under `frameworks/<name>/`, integrations under `integrations/<name>/`, and development topics under `development/`.
4. **Detect the framework with evidence:** run `python scripts/detect_framework.py <resource>` and verify file-and-line evidence. Ask the user when strong conflicts remain.
5. **Follow the five phases:** Analyze → Plan → Develop → Validate → Report.
6. **Use quick references:** [`references/api-reference.md`](references/api-reference.md), [`references/common-errors.md`](references/common-errors.md), [`references/compatibility-matrix.md`](references/compatibility-matrix.md), and [`references/official-documentation.md`](references/official-documentation.md). The source installed on the target server takes precedence.

### Extending Frameworks and Integrations

1. Create `frameworks/<framework>/SKILL.md` or `integrations/<integration>/SKILL.md`.
2. Add valid YAML frontmatter:
   ```yaml
   ---
   name: <kebab-case>
   description: <when and why the agent should use this module>
   ---
   ```
3. Use the standard sections: purpose, activation, knowledge/rules or process/API, examples, common errors, checklist, and references.
4. For a new framework, update the API and compatibility references, detection patterns, and framework detection guide.
5. For a new migration, add a complete mapping table and link it from `workflows/migrate-resource/SKILL.md`.
6. Update the module map in [`SKILL.md`](SKILL.md).
7. Run `python scripts/validate.py .`.
8. Add an agent test scenario under `tests/` when the behavior is not already covered.

### Scripts

Both scripts use the Python 3 standard library and require no package installation.

#### `scripts/detect_framework.py`

Detect a framework from one resource or a directory containing multiple resources:

```powershell
python scripts/detect_framework.py <resource-path>
python scripts/detect_framework.py <resources-directory>
python scripts/detect_framework.py --help
```

The script reads `fxmanifest.lua` and scans `*.lua` files. It reports framework scores and file-and-line evidence as JSON plus a text summary.

- Exit `0`: clear winner
- Exit `1`: strong conflict or contradiction; ask the user
- Exit `2`: no evidence or invalid path

#### `scripts/validate.py`

Validate the complete skill bundle:

```powershell
python scripts/validate.py .
```

The validator checks frontmatter, standard sections, and dangling relative Markdown links. It prints a PASS/FAIL result for every file and exits with `0` when all checks pass or `1` when any check fails.

### Tests

`tests/` contains 14 agent evaluation scenarios:

| File | Scenario |
|---|---|
| `01-qbx-job-resource.md` | Create a QBX job resource |
| `02-esx-job-resource.md` | Create an ESX job resource |
| `03-qbcore-job-resource.md` | Create a QBCore job resource |
| `04-analyze-undocumented-resource.md` | Analyze an undocumented resource |
| `05-refactor-obfuscated-lua.md` | Refactor obfuscated Lua |
| `06-migrate-esx-to-qbx.md` | Migrate ESX → QBX |
| `07-migrate-qbcore-to-esx.md` | Migrate QBCore → ESX |
| `08-callback-mismatch-debug.md` | Debug mismatched callbacks |
| `09-security-audit-events.md` | Audit net event security |
| `10-optimize-create-thread.md` | Optimize `CreateThread` / `Wait(0)` |
| `11-oxlib-with-qbcore.md` | Use ox_lib with QBCore |
| `12-oxinventory-with-qbx.md` | Use ox_inventory with QBX |
| `13-nui-callback-hang.md` | Debug a hanging NUI callback |
| `14-db-transfer-safety.md` | Safe DB money transfer (transaction guards) |

### References

- Router: [`SKILL.md`](SKILL.md)
- API reference: [`references/api-reference.md`](references/api-reference.md)
- Common errors: [`references/common-errors.md`](references/common-errors.md)
- Official documentation: [`references/official-documentation.md`](references/official-documentation.md)

---

## Tiếng Việt

Tiện ích kỹ năng dành cho AI agent và người phát triển xây dựng resource FiveM: phân tích, sửa lỗi, tối ưu, refactor, deobfuscate và migrate framework. Bộ này hỗ trợ **Qbox (`qbx_core`)**, **ESX Legacy (`es_extended`)** và **QBCore (`qb-core`)**.

Kiến thức được chia thành các file `SKILL.md` độc lập, kèm script Python kiểm tra và bộ kịch bản test agent.

### Cấu trúc thư mục

```text
fivem-development-skills/
├── SKILL.md                  # Router chính và các quy tắc bất biến
├── README.md                 # Tài liệu song ngữ này
├── core/                     # Nền tảng FiveM, Lua, manifest, event, export, debugging
├── frameworks/               # Kiến thức riêng của Qbox, ESX và QBCore
├── integrations/             # ox_lib, ox_inventory, oxmysql, target, voice, appearance
├── development/              # Resource, UI/NUI, database, hiệu năng, bảo mật, tương thích
├── reverse-engineering/      # Deobfuscate Lua, reconstruction, refactoring, behavior preservation
├── migration/                # Nhận diện framework và hướng dẫn migration
├── workflows/                # Quy trình phân tích, tạo, sửa, refactor và migrate
├── references/               # API, lỗi phổ biến, tương thích và tài liệu chính thức
├── scripts/                  # Nhận diện, validation và gộp skill thành một file
└── tests/                    # 14 kịch bản test agent
```

### Cách dùng trong AI agent

1. **Đọc router trước:** [`SKILL.md`](SKILL.md) là điểm vào. File này chứa quy tắc bất biến và bản đồ workflow.
2. **Chọn workflow theo loại công việc:**
   - Phân tích resource chưa biết → `workflows/analyze-resource/SKILL.md`
   - Tạo resource → `workflows/create-resource/SKILL.md`
   - Sửa lỗi → `workflows/fix-resource/SKILL.md` + `core/debugging/SKILL.md`
   - Refactor/deobfuscate → `workflows/refactor-resource/SKILL.md` + `reverse-engineering/`
   - Migration framework → `workflows/migrate-resource/SKILL.md` + `migration/`
3. **Chỉ nạp module liên quan:** framework tại `frameworks/<name>/`, tích hợp tại `integrations/<name>/`, chủ đề phát triển tại `development/`.
4. **Nhận diện framework bằng bằng chứng:** chạy `python scripts/detect_framework.py <resource>` và đối chiếu file:dòng. Khi phát hiện xung đột mạnh, hãy hỏi người dùng.
5. **Làm theo 5 giai đoạn:** Analyze → Plan → Develop → Validate → Report.
6. **Tra cứu nhanh:** [`references/api-reference.md`](references/api-reference.md), [`references/common-errors.md`](references/common-errors.md), [`references/compatibility-matrix.md`](references/compatibility-matrix.md) và [`references/official-documentation.md`](references/official-documentation.md). Source đang cài trên server được ưu tiên hơn tài liệu trong bộ này.

### Mở rộng framework và integration

1. Tạo `frameworks/<framework>/SKILL.md` hoặc `integrations/<integration>/SKILL.md`.
2. Thêm frontmatter YAML hợp lệ:
   ```yaml
   ---
   name: <kebab-case>
   description: <khi nào và vì sao agent nên dùng module này>
   ---
   ```
3. Dùng các mục chuẩn: mục đích, kích hoạt, kiến thức/quy tắc hoặc quy trình/API, ví dụ, lỗi thường gặp, checklist và tham chiếu.
4. Với framework mới, cập nhật API, compatibility matrix, mẫu nhận diện và hướng dẫn framework detection.
5. Với migration mới, thêm bảng mapping đầy đủ và liên kết từ `workflows/migrate-resource/SKILL.md`.
6. Cập nhật bản đồ module trong [`SKILL.md`](SKILL.md).
7. Chạy `python scripts/validate.py .`.
8. Thêm kịch bản test agent dưới `tests/` nếu hành vi chưa có test.

### Scripts

Hai script chỉ dùng Python 3 chuẩn (stdlib), không cần cài package.

#### `scripts/detect_framework.py`

Nhận diện framework cho một resource hoặc thư mục chứa nhiều resource:

```powershell
python scripts/detect_framework.py <đường-dẫn-resource>
python scripts/detect_framework.py <thư-mục-resource>
python scripts/detect_framework.py --help
```

Script đọc `fxmanifest.lua` và quét `*.lua`, sau đó trả về điểm từng framework cùng bằng chứng file:dòng dưới dạng JSON và tóm tắt text.

- Exit `0`: có framework thắng rõ
- Exit `1`: xung đột/mâu thuẫn mạnh, cần hỏi người dùng
- Exit `2`: không có bằng chứng hoặc đường dẫn sai

#### `scripts/validate.py`

Kiểm tra toàn bộ bộ skill:

```powershell
python scripts/validate.py .
```

Validator kiểm tra frontmatter, mục chuẩn và link Markdown tương đối bị treo. Script in PASS/FAIL cho từng file và trả exit code `0` khi tất cả đạt, `1` khi có lỗi.

### Tests

Thư mục `tests/` có 14 kịch bản đánh giá agent:

| File | Kịch bản |
|---|---|
| `01-qbx-job-resource.md` | Tạo job resource cho QBX |
| `02-esx-job-resource.md` | Tạo job resource cho ESX |
| `03-qbcore-job-resource.md` | Tạo job resource cho QBCore |
| `04-analyze-undocumented-resource.md` | Phân tích resource không tài liệu |
| `05-refactor-obfuscated-lua.md` | Refactor Lua đã obfuscate |
| `06-migrate-esx-to-qbx.md` | Migrate ESX → QBX |
| `07-migrate-qbcore-to-esx.md` | Migrate QBCore → ESX |
| `08-callback-mismatch-debug.md` | Debug callback lệch hệ |
| `09-security-audit-events.md` | Audit bảo mật net event |
| `10-optimize-create-thread.md` | Tối ưu `CreateThread` / `Wait(0)` |
| `11-oxlib-with-qbcore.md` | Dùng ox_lib với QBCore |
| `12-oxinventory-with-qbx.md` | Dùng ox_inventory với QBX |
| `13-nui-callback-hang.md` | Debug NUI callback bị treo |
| `14-db-transfer-safety.md` | Chuyển tiền DB an toàn (guard của transaction) |

### Tham chiếu

- Router: [`SKILL.md`](SKILL.md)
- API tra nhanh: [`references/api-reference.md`](references/api-reference.md)
- Lỗi phổ biến: [`references/common-errors.md`](references/common-errors.md)
- Tài liệu chính thức: [`references/official-documentation.md`](references/official-documentation.md)
