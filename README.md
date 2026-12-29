# Bộ skill xây dựng câu hỏi nghiên cứu

Bốn skill giúp bạn đi từ vài bài báo đã đọc tới một câu hỏi nghiên cứu bảo vệ được, với trích dẫn đã đối chiếu bài gốc. Dùng được với ChatGPT, claude.ai và Claude Code. *([English below](#english))*

| Skill | Bạn đưa vào | Bạn nhận được |
|---|---|---|
| **1. Tìm cơ hội**<br>`find-research-opportunities` | Vài bài báo cốt lõi | Tối đa 5 cơ hội: mâu thuẫn, khoảng trống đáng lấp, giả định ngầm, lý thuyết cần kiểm chứng. Mỗi cơ hội có câu trích và số trang |
| **2. Dựng câu hỏi**<br>`build-research-question` | Một cơ hội bạn chọn | Một phiếu gồm câu hỏi do bạn viết, lý do, và mỗi kết quả có thể xảy ra dạy ta điều gì |
| **3. Thử thách đóng góp**<br>`stress-test-contribution` | Câu hỏi, abstract hoặc proposal | Điểm yếu nhất, trích đúng câu của bạn, kèm cách sửa nhỏ nhất. Không chấm điểm |
| **Kiểm trích dẫn**<br>`check-citations` | Bài viết có trích dẫn và các bài báo gốc | Bảng từng câu: đoạn gốc, số trang, kết luận và cách sửa nhỏ nhất. NotebookLM (nay là Gemini Notebook) giúp tìm đoạn, bài gốc quyết định đúng sai |

Dùng lần lượt 1, 2, 3 hoặc dùng riêng từng skill. Kiểm trích dẫn vào hai lúc: khi một bài trở thành chỗ dựa cho lập luận, và khi câu chữ đã ổn định trước khi nộp. Bộ này giúp chọn phép so sánh tối thiểu để biết câu hỏi có trả lời được hay không. Thiết kế nghiên cứu chi tiết và viết proposal là các bước sau.

## Phiên bản 1.4.0 · Management và empirical AI

- [Bốn thẻ bài mẫu](docs/the-bai-mau.md) · **Mới.** Các bài NLP, XAI và data mining đã khiến người đọc xem lại một niềm tin: họ nhắm vào đâu, thử thế nào, yếu ở đâu và bị đáp lại ra sao.
- [Hướng dẫn với sáu ví dụ từ toàn văn](docs/problematization-ai.md) · Từ một điểm benchmark đến câu hỏi nghiên cứu, có dẫn vị trí bảng và phụ lục.

**Một bài rất gần có thể bác bỏ lời tuyên bố “lần đầu tiên” mà vẫn để ngỏ một câu hỏi quan trọng.** Khi gặp bài đó, hãy chỉ ra kết quả nào bạn chấp nhận, suy luận nào còn cần một giả định và quan sát nào có thể phân biệt hai cách giải thích. Nếu tác giả đã công khai giới hạn, hãy ghi nhận điều đó. Chỉ gọi một giả định là ngầm khi có căn cứ trong văn bản.

Ví dụ, [Kohli (2026), tr. 97](https://aclanthology.org/2026.pandora-1.4.pdf#page=10) nêu rõ rằng khi giảm số phiếu dùng để huấn luyện, tác giả vẫn dùng toàn bộ 100 phiếu mỗi mục ở tập validation để chọn thời điểm dừng. Nếu ngân sách phải chi cho cả hai tập, cách phân bổ tối ưu có thể thay đổi. Đây là một suy luận cần kiểm tra. Muốn đánh giá tính mới, còn phải đọc các nghiên cứu về phân bổ nhãn và lựa chọn mô hình.

| Khi cần | Hướng dẫn mới trong từng gói |
|---|---|
| Tìm cơ hội | [Đối chiếu bài gần nhất và bảy câu hỏi về bằng chứng](skills/find-research-opportunities/references/empirical-ai.md) |
| Tìm phép thử | [Năm nước đi, lời giải thích đối thủ và khi nào không nên dùng](skills/find-research-opportunities/references/exemplar-moves.md) |
| Xây câu hỏi | [Chốt đại lượng cần đo và điều học được từ từng kết quả](skills/build-research-question/references/empirical-ai.md) |
| Phản biện | [Chọn baseline công bằng, kiểm tra rò rỉ, ngân sách, mẫu số và khả năng chạy lại](skills/stress-test-contribution/references/empirical-ai.md) |
| Kiểm trích dẫn | [Đọc lại từng ô trong bảng, đơn vị và chú thích](skills/check-citations/references/empirical-ai.md) |

Các hướng dẫn này dùng khi lập luận phụ thuộc vào mô hình, benchmark hoặc cách đo bằng dữ liệu. Với câu hỏi thuần lý thuyết, bạn vẫn dùng quy trình cũ. Từng gói hoạt động độc lập. Nếu đã cài từ ZIP, hãy cập nhật các bản đã tải lên bằng tệp mới trong [dist](dist). Việc đẩy code lên GitHub chỉ cập nhật repo.

## Cài đặt

Tải các tệp ZIP trong thư mục [`dist`](dist) về máy (bấm vào từng tệp rồi chọn **Download raw file**). Mỗi tệp là một skill, tải lên lần lượt từng tệp.

**ChatGPT:** mở **Plugins** ở thanh bên, chọn tab **Skills**, bấm **Add**, rồi **Upload from your computer**. OpenAI mở tính năng này cho tài khoản Business, Enterprise, Healthcare và Edu. Nếu không thấy nút tải lên, có thể quản trị viên workspace đã tắt.

**claude.ai:** mở **Plugins** ở thanh bên (hoặc [claude.ai/plugins](https://claude.ai/plugins)), bấm **Add**, chọn **Upload plugin**, rồi chọn tệp ZIP. Nếu thanh bên còn mục **Customize**, vào **Customize**, **Skills**, bấm **+**, **Create skill**, **Upload a skill**. Cần bật **Code execution and file creation** trong **Settings**, **Capabilities**.

**Claude Code:** chọn một trong hai cách, dùng cả hai thì mỗi skill hiện hai lần.

- Đăng nhập cùng tài khoản claude.ai: skill đã tải lên ở trên tự có, không cần làm gì thêm (cần Claude Code 2.1.273 trở lên).
- Bạn cũng có thể cài trực tiếp từ GitHub bằng hai lệnh dưới đây.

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

Ví dụ cho dự án AI dùng dữ liệu lưu trữ

- “Bài gần nhất cũng dùng ChaosNLI. Tách kết quả đã biết, giới hạn tác giả tự nêu và giả định mình đang suy ra. Chỉ dùng dữ liệu công khai, không tuyển người.”
- “Phản biện nhận định rằng thay đổi câu chữ cho thấy startup đổi thị trường. Đánh giá riêng đóng góp cho CS và Strategy. Nêu phép kiểm tra nhỏ nhất có thể khiến bạn đổi kết luận.”
- “Mình nghi phần thắng của phương pháp này đến từ thứ đi kèm. Nêu lời giải thích đối thủ và phép thử tách hai bên.”
- “Kiểm lại tuyên bố tiết kiệm 50% nhãn. Đối chiếu bảng chính với phụ lục và tính cả chi phí chọn checkpoint.”

Nếu skill không tự chạy, gọi thẳng tên nó:

- ChatGPT: gõ `@` rồi chọn skill.
- claude.ai: viết "dùng skill stress-test-contribution".
- Claude Code: gõ `/` rồi chọn skill. Cài bằng hai lệnh ở trên thì tên đầy đủ là `/research-question-skills:stress-test-contribution`.

## Giới hạn

- Skill 2 hỏi bạn trước và chỉ gợi ý câu chữ khi bạn yêu cầu. Bạn là người phải bảo vệ câu hỏi, nên câu hỏi nên là của bạn.
- Skill không biết hết tài liệu trong ngành. Câu "chưa có ai nghiên cứu" luôn cần một lần tìm kiếm có ghi lại.
- `check-citations` cần toàn văn bài báo. Chỉ có abstract thì câu đó được ghi là chưa kiểm đủ. Tải bài lên NotebookLM là gửi tệp cho Google, nên đừng tải bài bạn không được phép chia sẻ.
- Khung problematization ban đầu dựa vào khoa học xã hội, phần lớn về quản trị. Các ví dụ AI giúp chuyển cách đặt vấn đề sang kiểm tra phép đo và so sánh thực nghiệm. Chúng không chứng minh một research gap đang tồn tại.
- Skill nói được độc giả nào có thể thấy ý tưởng hiển nhiên hay vô lý, và vì sao. Nó không thay được việc hỏi người thật.

## Sửa skill

1. Sửa `SKILL.md` hoặc tệp trong `references/`.
2. Chạy `python scripts/build.py` để kiểm tra và tạo lại các tệp ZIP.
3. Tải ZIP mới lên ChatGPT hoặc claude.ai. Claude Code đồng bộ từ claude.ai thì tự nhận bản mới khi mở phiên sau.
4. Nếu Claude Code cài bằng hai lệnh ở trên: tăng `version` trong `.claude-plugin/plugin.json`, đẩy lên GitHub, rồi chạy `claude plugin marketplace update research-question-skills` và `claude plugin update research-question-skills@research-question-skills`.

Chạy `python scripts/verify.py` để đối chiếu gói ZIP với mã nguồn và kiểm tra cấu trúc các ca thử. Lệnh này không gọi mô hình. Để đánh giá hành vi, dùng `prompt.md` của từng ca trong `evals/`, đặt tệp đầu vào theo `case.yaml` nếu có, rồi đối chiếu câu trả lời với từng tiêu chí trong `graders/`. Dữ liệu trong các ca thử là hư cấu.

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

### Đọc thêm về empirical AI

- [Truong et al. (2026). A Tutorial on Measurement Science for Language Model Evaluation](https://aclanthology.org/2026.aacl-tutorials.3.pdf) · Phân tích phạm vi của kết luận và động lực tối ưu điểm.
- [Afli & Frank (2026). The Benchmark Is Not the Construct: Toward Distribution-Based Evaluation in NLP](https://aclanthology.org/2026.findings-emnlp.1992.pdf) · Kiểm tra kết quả khi điều kiện đánh giá thay đổi.
- [Herrmann et al. (2024). Position: Why We Must Rethink Empirical Research in Machine Learning](https://proceedings.mlr.press/v235/herrmann24b.html) · Phân biệt khám phá từ dữ liệu và kiểm chứng một dự đoán.
- [Baan et al. (2022). Stop Measuring Calibration When Humans Disagree](https://aclanthology.org/2022.emnlp-main.124/) · Xác định mục tiêu khi người gán nhãn bất đồng.
- [Zhang, Gong & Choi (2021). Learning with Different Amounts of Annotation: From Zero to Many Labels](https://aclanthology.org/2021.emnlp-main.601/) · Đánh đổi giữa số mẫu và số nhãn trên mỗi mẫu.
- [Kohli (2026). Metric-Dependent Annotation Saturation for Learning from Label Distributions](https://aclanthology.org/2026.pandora-1.4.pdf) · Kiểm tra giới hạn của kết luận về số nhãn cần thiết.

Nguồn của bốn thẻ nằm ngay trong [từng thẻ](docs/the-bai-mau.md), kèm mức độ đã đọc.

---

## English

Four skills that take you from a few papers to a research question you can defend, with citations checked against their sources. They work in ChatGPT, claude.ai and Claude Code, and answer in your language.

1. **find-research-opportunities** reads your papers and lists up to five opportunities: contradictions, gaps that matter, hidden assumptions and theories worth testing. Each has a quote and a page.
2. **build-research-question** interviews you and helps you write one question, the reason behind it, and what each result would teach. It suggests wording only when you ask.
3. **stress-test-contribution** finds the weakest point of a question, abstract or proposal and the smallest fix. It gives no scores.
4. **check-citations** checks whether each source really says what your sentence claims, at any stage. NotebookLM helps to find the passage, and the paper itself settles the verdict.

**Version 1.4.0** adds four exemplar cards and five reusable moves for challenging an accepted result, plus checks for dropped outputs, compute limits and unpinned hosted models. The social science workflow has covered empirical AI, NLP and data mining since 1.3.0. Compare the nearest paper at the level of its claim, evidence and assumptions. Retire a first-study claim when the test already exists. Keep a narrower question only when it would resolve a real uncertainty. Each ZIP includes its own guide. Upload the new ZIPs to update manually installed copies.

See the [four exemplar cards](docs/the-bai-mau.md) and the [six worked readings](docs/problematization-ai.md), both in Vietnamese, for the reasoning and source locations.

Try “Compare these studies on the same benchmark. What did each actually test, which limitations did the authors disclose, and what observation could distinguish the remaining explanations?”

**Install.** Download the ZIP files from [`dist`](dist) and upload them one by one. In ChatGPT (Business, Enterprise, Healthcare or Edu), go to Plugins, Skills, Add, Upload from your computer. In claude.ai, go to [Plugins](https://claude.ai/plugins), Add, Upload plugin, with code execution switched on. Claude Code picks them up from the same claude.ai account. Without one, run the two commands above.
