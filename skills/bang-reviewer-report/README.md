# Bang-Reviewer-Report

Skill cho Claude Code, Codex và Antigravity: soát, chấm điểm và sửa báo cáo, luận văn, đồ án (.tex, .docx, .md; file PDF thì chỉ soát và đưa câu thay thế).

## Cài đặt

Cài plugin theo [README ở gốc repo](../../README.md) (Claude Code, Codex, Antigravity), rồi mở phiên mới. Với Claude Code có thể chép cả thư mục `bang-reviewer-report` vào:
- Windows: `C:/Users/<tên bạn>/.claude/skills/`
- macOS / Linux: `~/.claude/skills/`

**Cần có:** Python 3.9 trở lên, không cần cài thêm thư viện. Muốn đọc PDF thì cài Poppler (có lệnh `pdftotext`, `pdftoppm`). Muốn dựng lại PDF từ LaTeX thì cần `latexmk` hoặc `tectonic`.

Kiểm tra: `python scripts/measure.py --selftest` phải in ra `selftest ok`.

## Cách dùng

- `/bang-reviewer-report đường/dẫn/main.tex` (cài bằng plugin thì gõ `/bang-skills:bang-reviewer-report`)
- "Soát và sửa report này cho tôi: ..."
- "Chỉ review thôi, đừng sửa: ..."
- "Sửa report theo góp ý của thầy trong file này: ..."

Skill soát, chấm điểm, sao lưu bản gốc, sửa, rồi soát lại. Kết quả nằm trong `REVIEW_v1.md`, `REVIEW_v2.md` cạnh báo cáo. Skill không tự thêm số liệu hay nguồn; chỗ thiếu sẽ được liệt kê để bạn trả lời.

## Chỉnh cho hợp với bạn

- Thêm góp ý của thầy cô bạn vào `references/style_rules.md`, hoặc để file góp ý cạnh báo cáo.
- Có bài mẫu muốn viết theo thì bỏ file PDF vào `references/`.

## Lưu ý

- Bộ quy tắc viết cho luận văn tiếng Anh ngành AI ở FPT; báo cáo khác vẫn dùng được nhưng nên đưa kèm mẫu của môn học.
- Điểm số chỉ là ước lượng. Hãy đọc lại mọi chỗ đã sửa, nhất là file Word.
