# Từ một kết quả AI đến một câu hỏi đáng kiểm chứng

Một nhóm báo cáo mô hình đạt 95% số lượt hoàn thành tác vụ. Bạn có chấp nhận kết quả đó mà vẫn nghi ngờ việc người dùng ra quyết định tốt hơn không? Nếu có, hãy viết ra bằng chứng còn thiếu giữa hai nhận định. Đây là ví dụ giả định.

Hướng dẫn này vận dụng *problematization* vào nghiên cứu AI thực nghiệm. Sáu bài dưới đây cung cấp ví dụ về cách đánh giá một suy luận. Việc đặt chúng vào cùng một quy trình là cách tổng hợp của repo. Không mặc định các tác giả dùng phương pháp của Alvesson và Sandberg hay cùng chia sẻ một giả định.

Sáu bài này dạy cách kiểm tra một suy luận, không phải sáu mẫu mực về problematization. Kohli chẳng hạn đã tự công khai giới hạn được dùng ở đây, nên không có giả định ngầm nào để lật. Muốn học cách *tạo ra* một thách thức, đọc [bốn thẻ bài mẫu](the-bai-mau.md).

## Đọc một bài gần đề tài như thế nào?

1. **Ghi nhận điều đã biết.** Chép câu kết luận ngắn kèm vị trí. Tìm thí nghiệm mạnh nhất, cả trong phụ lục. Bài đó quan sát ai hoặc cái gì, tại thời điểm nào, theo tiêu chí nào?
2. **Tìm bước suy luận.** Ai đi từ kết quả quan sát được tới một kết luận rộng hơn? Nếu chính bạn đang thử áp dụng kết quả, hãy ghi rõ đây là giả thuyết ứng dụng của bạn.
3. **Thử bảo vệ cách hiểu cũ.** Trong điều kiện nào kết luận đó hợp lý? Tìm nơi tác giả đã xét phản ví dụ, thừa nhận giới hạn hoặc kiểm tra cách giải thích cạnh tranh.
4. **Tạo phép thử phân biệt.** Đặt hai cách giải thích cùng phù hợp với kết quả cũ vào một tình huống mà chúng dự đoán khác nhau. Xác định biến cần giữ nguyên và cách kiểm tra việc giữ nguyên đó.
5. **Đặt điều kiện từ bỏ.** Nêu phát hiện nào khiến đóng góp dự kiến biến mất. Phân biệt chênh lệch nhỏ được ước lượng đủ chính xác với dữ liệu chưa đủ phân biệt hai hướng.
6. **Đọc tiếp trước khi tuyên bố mới.** Tìm theo tên phép đo, cách giải thích cạnh tranh, bài dẫn sau và thí nghiệm bổ sung. Ghi rõ truy vấn, ngày và phạm vi tìm. Một bài có thể đồng thời là bằng chứng bác bỏ tuyên bố ưu tiên và là baseline cho phép thử tiếp theo.

## Sáu bài, sáu cách đọc

### 1. Giữ lại phần đúng của kết luận

[Sang Truong, Serena Wang, Rodolfo Corona & Sanmi Koyejo (2026). A Tutorial on Measurement Science for Language Model Evaluation](https://aclanthology.org/2026.aacl-tutorials.3.pdf) · Tutorial, tr. 20–26, nhất là §1 và §4.

Tác giả phân biệt sai số do lấy mẫu với sai lệch do xác định sai mục tiêu. Họ lần lượt xét sáu vấn đề gồm tổng hợp benchmark, so sánh trên tập câu hỏi khác nhau, chuyển ngữ, triển khai, động lực tối ưu điểm và giới hạn của tập kiểm thử kín. Mỗi lần, họ xác định phần hợp lý của nhận định, điều kiện khiến nó thất bại và cách kết luận có căn cứ hơn.

**Vận dụng.** Với ví dụ 95% ở trên, tăng số lượt thử có thể giúp ước lượng tỷ lệ hoàn thành chính xác hơn. Muốn suy luận về chất lượng quyết định, cần xác định kết quả mong muốn và tìm bằng chứng độc lập về nó. Nếu chỉ có log, có thể kiểm tra tỷ lệ vi phạm ràng buộc được ghi rõ trước lượt hành động. Phép đo đó chưa cho biết người dùng cảm thấy thế nào hoặc có bị thao túng hay không.

### 2. Kiểm tra giá trị của việc kết hợp những kỹ thuật đã có

[Haithem Afli & Manuel Frank (2026). The Benchmark Is Not the Construct: Toward Distribution-Based Evaluation in NLP](https://aclanthology.org/2026.findings-emnlp.1992.pdf) · Position paper có hai minh hoạ, tr. 42441–42465, nhất là §4–6 và Phụ lục B–C.

Tác giả ghi nhận HTEB là tiền nhiệm thực nghiệm gần nhất theo đánh giá của họ. HTEB cũng do chính hai tác giả này viết (Frank & Afli, 2026a trong danh mục của bài), nên đây là so sánh với công trình trước của mình. Đóng góp họ đề xuất là liên kết định nghĩa năng lực, cách tạo mẫu, biến đổi hợp lệ, đánh giá lặp và báo cáo theo phạm vi kết luận. Một bootstrap trên tập cố định không thể tự trả lời điều gì sẽ xảy ra nếu đổi cách đặt câu hỏi.

Với 14 mô hình, 3.000 câu hỏi từ 1.000 đoạn SQuAD và sáu lượt chạy, thứ hạng chung khá ổn định. Khoảng tin cậy 95% của cả năm so sánh cặp RoBERTa-base và XLM-R-large đều chứa 0. Thứ hạng điểm ước lượng có lúc đổi chỗ. Bằng chứng này chưa xác lập mô hình nào tốt hơn, cũng chưa chứng minh tương đương (Bảng 4–5).

**Vận dụng.** Tách phương án minh hoạ có người chấm khỏi phép kiểm tra tự động mà B.1 mô tả cho lần chạy thực tế. Bảng 3 cho biết 3.071 trong 18.000 lần biến đổi ngữ cảnh đã quay về đầu vào gốc. Ghi riêng các lần quay về và các lỗi đầu ra. Với Knights & Knaves, bộ giải xác nhận nghiệm duy nhất sau biến đổi và nghiệm phải thay đổi. Giữ nguyên năng lực cần đo đôi khi đòi hỏi tính lại nhãn đúng.

### 3. Dùng phản ví dụ để kiểm tra metric

[Joris Baan, Wilker Aziz, Barbara Plank & Raquel Fernández (2022). Stop Measuring Calibration When Humans Disagree](https://aclanthology.org/2022.emnlp-main.124.pdf) · EMNLP, tr. 1892–1915, §3–5, Bảng 1 và Phụ lục C.

Nếu mục tiêu là tái tạo phân phối phiếu quan sát, một oracle trả đúng phân phối ấy phải đạt sai số bằng 0. Trên ChaosNLI-SNLI, oracle đạt DistCE bằng 0 nhưng ECE theo nhãn đa số bằng 0,25. Hai phép đo có đích khác nhau. Nhãn đa số vẫn có thể phù hợp khi quyết định đa số chính là mục tiêu.

**Vận dụng.** Hãy tạo một trường hợp mô hình đạt mục tiêu hoàn hảo. Nếu metric vẫn phạt mô hình, kiểm tra lại suy luận từ điểm sang mục tiêu. Khi trích kết quả temperature scaling, ghi rõ nhiệt độ được chọn trên tập test trong miền để khảo sát trường hợp oracle. Tác giả cũng nêu giới hạn của việc coi một nhóm người gán nhãn là đại diện cho tất cả mọi người.

### 4. Đọc đúng đối chứng trước khi tuyên bố trùng đề tài

[Shujian Zhang, Chengyue Gong & Eunsol Choi (2021). Learning with Different Amounts of Annotation: From Zero to Many Labels](https://aclanthology.org/2021.emnlp-main.601.pdf) · EMNLP, tr. 7620–7632, §2, §4.4–4.5 và Phụ lục C–D.

Bài dùng lại dữ liệu có sẵn để xét cách phân bổ nhãn huấn luyện. Bảng 11 đối chiếu 6.000 mẫu mỗi mẫu một nhãn với 1.000 mẫu một nhãn cộng 500 mẫu mỗi mẫu mười nhãn. §4.4 còn thử 1.000 mẫu một nhãn so với 500 mẫu hai nhãn. Câu hỏi chung về độ rộng và độ sâu đã có đối chứng trực tiếp.

**Vận dụng.** Kiểm tra số liệu từng bảng. Ở [Bảng 10](https://aclanthology.org/2021.emnlp-main.601.pdf#page=13), phép tính của chúng tôi từ hai dòng in trên trang cho 130K + 0,5K × 20 = 140K và 145K + 5K × 5 = 170K. Chú thích ghi 150K mỗi dòng. Một cách đọc có thể là số mẫu bị in nhầm: nếu cả ba dòng nhiều nhãn đều dùng 1K mẫu thì tổng đúng bằng 150K. Đây là phỏng đoán của chúng tôi. Cần đối chiếu mã hoặc đính chính mới biết cấu hình thực chạy. Không dùng riêng điểm này để bác bỏ các bảng khác.

### 5. Đổi câu hỏi khi tác giả đã nêu giới hạn

[Guneet Kohli (2026). Metric-Dependent Annotation Saturation for Learning from Label Distributions](https://aclanthology.org/2026.pandora-1.4.pdf) · PANDORA, tr. 88–104, Bảng 3, tr. 97 và Phụ lục B, D, G–I.

Trên ChaosNLI, với DeBERTa và mười phiếu huấn luyện mỗi mục, Bảng 3 báo cáo khoảng 91% phần cải thiện về KL và 74% phần cải thiện về tương quan entropy. Mốc so sánh đi từ hard label tới 100 phiếu. Tác giả giữ số mục cố định và dùng đủ 100 phiếu mỗi mục validation để chọn checkpoint. Cả hai giới hạn đều được công khai. Bài còn xét Dirichlet smoothing, phiếu giữ lại và Dawid–Skene trên DICES.

**Vận dụng.** Một nhóm muốn áp dụng kết quả có thể dự đoán rằng thứ tự ưu tiên giữa hai cách chia nhãn vẫn giữ nguyên khi tính cả validation. Cách giải thích cạnh tranh là nhiễu khi chọn checkpoint khiến thứ tự thay đổi. So sánh cùng tổng số phiếu phát triển, giữ riêng test chung, thêm đối chứng dùng số bước huấn luyện định trước để xét vai trò của chọn checkpoint. Đây là đề xuất của repo, chưa xác minh tính mới. Chia số phiếu theo mục cũng chưa bảo đảm đã tách người gán nhãn theo danh tính.

### 6. Xác định loại đóng góp trước khi yêu cầu bằng chứng

[Moritz Herrmann et al. (2024). Position: Why We Must Rethink Empirical Research in Machine Learning](https://proceedings.mlr.press/v235/herrmann24b.html) · ICML, §2–5 và Glossary, trang PDF 19–20.

Tác giả phân biệt khám phá để hiểu hiện tượng với khám phá trong quá trình phát triển phương pháp. Họ đặt khám phá và kiểm chứng trên một phổ, đồng thời bảo vệ vai trò của so sánh trung lập và lặp lại nghiên cứu. Chạy lại đúng mã và dữ liệu chỉ kiểm tra được một phần của độ tin cậy.

**Vận dụng.** Ghi rõ quyết định nào xuất hiện sau khi xem pilot, quyết định nào được cố định trước đánh giá độc lập và độ bất định nào chưa đo được. Một nghiên cứu tìm điều kiện thất bại của phép đo có thể có đóng góp ngay cả khi dùng nguyên mô hình có sẵn.

## Tự kiểm tra trước khi đưa vào proposal

- Bài gần nhất đã trả lời chính xác phần nào? Có đối chứng hoặc phụ lục nào khiến mình phải bỏ tuyên bố mới?
- Bằng chứng nào cho thấy có người thực sự dùng phép suy luận mình chất vấn?
- Phép kiểm tra có lặp lại chính giả định đang bị nghi ngờ không?
- Sau phép so sánh, hai bên còn khác nhau ở điểm nào nữa? Điểm đó có tạo ra cùng kết quả không?
- Bao nhiêu mục đã được gửi, bao nhiêu mục được chấm? Câu trả lời hỏng, từ chối hoặc bỏ trống được tính thế nào?
- Mình có đủ máy, tiền và thời gian để chạy không? Nếu dùng mô hình qua API, mình đã ghi phiên bản và ngày gọi chưa?
- Với dữ liệu sẵn có, mình có thể phân biệt hai cách giải thích đến mức nào? Nếu chưa đủ, kết luận hẹp nhất còn đáng biết là gì?

**Phạm vi.** Đối chiếu sáu toàn văn ngày 29/12/2026, gồm phụ lục nếu có. Các đoạn vận dụng là phân tích của repo. Chưa chạy lại mã của các bài, xác minh độc lập mọi tài liệu họ dẫn hoặc thực hiện systematic review. Tên bài và vị trí giúp người đọc kiểm tra lại lập luận.
