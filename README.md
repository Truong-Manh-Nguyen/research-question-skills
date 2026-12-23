# Bộ skill xây dựng câu hỏi nghiên cứu

Bốn skill giúp bạn đi từ vài bài báo đã đọc tới một câu hỏi nghiên cứu bảo vệ được, với trích dẫn đã đối chiếu bài gốc. Dùng được với ChatGPT, claude.ai và Claude Code. *([English below](#english))*

| Skill | Bạn đưa vào | Bạn nhận được |
|---|---|---|
| **1. Tìm cơ hội**<br>`find-research-opportunities` | Vài bài báo cốt lõi | Tối đa 5 cơ hội: mâu thuẫn, khoảng trống đáng lấp, giả định ngầm, lý thuyết cần kiểm chứng. Mỗi cơ hội có câu trích và số trang |
| **2. Dựng câu hỏi**<br>`build-research-question` | Một cơ hội bạn chọn | Một phiếu gồm câu hỏi do bạn viết, lý do, và mỗi kết quả có thể xảy ra dạy ta điều gì |
| **3. Thử thách đóng góp**<br>`stress-test-contribution` | Câu hỏi, abstract hoặc proposal | Điểm yếu nhất, trích đúng câu của bạn, kèm cách sửa nhỏ nhất. Không chấm điểm |
| **Kiểm trích dẫn**<br>`check-citations` | Bài viết có trích dẫn và các bài báo gốc | Bảng từng câu: đoạn gốc, số trang, kết luận và cách sửa nhỏ nhất. NotebookLM (nay là Gemini Notebook) giúp tìm đoạn, bài gốc quyết định đúng sai |

Dùng lần lượt 1, 2, 3 hoặc dùng riêng từng skill. Kiểm trích dẫn vào hai lúc: khi một bài trở thành chỗ dựa cho lập luận, và khi câu chữ đã ổn định trước khi nộp. Bộ này dừng trước phần chọn phương pháp và viết proposal.

## Cài đặt

Tải các tệp ZIP trong thư mục [`dist`](dist) về máy (bấm vào từng tệp rồi chọn **Download raw file**). Mỗi tệp là một skill, tải lên lần lượt từng tệp.

**ChatGPT:** mở **Plugins** ở thanh bên, chọn tab **Skills**, bấm **Add**, rồi **Upload from your computer**. OpenAI mở tính năng này cho tài khoản Business, Enterprise, Healthcare và Edu. Nếu không thấy nút tải lên, có thể quản trị viên workspace đã tắt.

**claude.ai:** mở **Plugins** ở thanh bên (hoặc [claude.ai/plugins](https://claude.ai/plugins)), bấm **Add**, chọn **Upload plugin**, rồi chọn tệp ZIP. Nếu thanh bên còn mục **Customize**, vào **Customize**, **Skills**, bấm **+**, **Create skill**, **Upload a skill**. Cần bật **Code execution and file creation** trong **Settings**, **Capabilities**.

**Claude Code:** chọn một trong hai cách, dùng cả hai thì mỗi skill hiện hai lần.

- Đăng nhập cùng tài khoản claude.ai: skill đã tải lên ở trên tự có, không cần làm gì thêm (cần Claude Code 2.1.273 trở lên).
- Không dùng claude.ai: chạy hai lệnh dưới đây. Repo để riêng tư nên máy phải đăng nhập sẵn GitHub.

```
claude plugin marketplace add Truong-Manh-Nguyen/research-question-skills
claude plugin install research-question-skills@research-question-skills
```

## Cách dùng

Đính kèm bài báo hoặc dán văn bản, rồi nói bình thường. Ví dụ:

- "Đọc 4 bài này rồi tìm khoảng trống đáng làm giúp mình."
- "Mình chọn cơ hội số 2, giúp mình xây dựng câu hỏi nghiên cứu."
- "Phản biện abstract này, đóng góp đã đủ mạnh chưa?"
- "Kiểm trích dẫn đoạn này bằng NotebookLM giúp mình."

Nếu skill không tự chạy, gọi thẳng tên nó:

- ChatGPT: gõ `@` rồi chọn skill.
- claude.ai: viết "dùng skill stress-test-contribution".
- Claude Code: gõ `/` rồi chọn skill. Cài bằng hai lệnh ở trên thì tên đầy đủ là `/research-question-skills:stress-test-contribution`.

## Giới hạn

- Skill 2 hỏi bạn trước và chỉ gợi ý câu chữ khi bạn yêu cầu. Bạn là người phải bảo vệ câu hỏi, nên câu hỏi nên là của bạn.
- Skill không biết hết tài liệu trong ngành. Câu "chưa có ai nghiên cứu" luôn cần một lần tìm kiếm có ghi lại.
- `check-citations` cần toàn văn bài báo. Chỉ có abstract thì câu đó được ghi là chưa kiểm đủ. Tải bài lên NotebookLM là gửi tệp cho Google, nên đừng tải bài bạn không được phép chia sẻ.
- Tám bài gốc của ba skill đầu đều thuộc khoa học xã hội, phần lớn về quản trị. Ngành khác có thể có chuẩn khác.
- Skill nói được độc giả nào có thể thấy ý tưởng hiển nhiên hay vô lý, và vì sao. Nó không thay được việc hỏi người thật.

## Sửa skill

1. Sửa `SKILL.md` hoặc tệp trong `references/`.
2. Chạy `python scripts/build.py` để kiểm tra và tạo lại các tệp ZIP.
3. Tải ZIP mới lên ChatGPT hoặc claude.ai. Claude Code đồng bộ từ claude.ai thì tự nhận bản mới khi mở phiên sau.
4. Nếu Claude Code cài bằng hai lệnh ở trên: tăng `version` trong `.claude-plugin/plugin.json`, đẩy lên GitHub, rồi chạy `claude plugin marketplace update research-question-skills` và `claude plugin update research-question-skills@research-question-skills`.

Mỗi skill có vài ca kiểm thử trong thư mục `evals/`. Tài liệu trong đó là hư cấu và có cài lỗi sẵn.

## Nguồn

Repo chỉ chứa câu trích ngắn có ghi nguồn, không chứa toàn văn bài báo.

- Alvesson, M., & Sandberg, J. (2011). Generating research questions through problematization. *Academy of Management Review, 36*(2), 247-271.
- Colquitt, J. A., & Zapata-Phelan, C. P. (2007). Trends in theory building and theory testing: A five-decade study of the *Academy of Management Journal*. *Academy of Management Journal, 50*(6), 1281-1303.
- Corley, K. G., & Gioia, D. A. (2011). Building theory about theory building: What constitutes a theoretical contribution? *Academy of Management Review, 36*(1), 12-32.
- Davis, M. S. (1971). That's interesting! Towards a phenomenology of sociology and a sociology of phenomenology. *Philosophy of the Social Sciences, 1*(2), 309-344.
- Locke, K., & Golden-Biddle, K. (1997). Constructing opportunities for contribution: Structuring intertextual coherence and "problematizing" in organizational studies. *Academy of Management Journal, 40*(5), 1023-1062.
- Sandberg, J., & Alvesson, M. (2011). Ways of constructing research questions: Gap-spotting or problematization? *Organization, 18*(1), 23-44.
- Tihanyi, L. (2020). From "that's interesting" to "that's important". *Academy of Management Journal, 63*(2), 329-331.
- Whetten, D. A. (1989). What constitutes a theoretical contribution? *Academy of Management Review, 14*(4), 490-495.

---

## English

Four skills that take you from a few papers to a research question you can defend, with citations checked against their sources. They work in ChatGPT, claude.ai and Claude Code, and answer in your language.

1. **find-research-opportunities** reads your papers and lists up to five opportunities: contradictions, gaps that matter, hidden assumptions and theories worth testing. Each has a quote and a page.
2. **build-research-question** interviews you and helps you write one question, the reason behind it, and what each result would teach. It suggests wording only when you ask.
3. **stress-test-contribution** finds the weakest point of a question, abstract or proposal and the smallest fix. It gives no scores.
4. **check-citations** checks whether each source really says what your sentence claims, at any stage. NotebookLM helps to find the passage, and the paper itself settles the verdict.

**Install.** Download the ZIP files from [`dist`](dist) and upload them one by one. In ChatGPT (Business, Enterprise, Healthcare or Edu), go to Plugins, Skills, Add, Upload from your computer. In claude.ai, go to [Plugins](https://claude.ai/plugins), Add, Upload plugin, with code execution switched on. Claude Code picks them up from the same claude.ai account. Without one, run the two commands above.
