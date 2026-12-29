# Bài mẫu: học cách problematize từ các bài đã làm được

Bốn thẻ dưới đây mổ xẻ những bài đã khiến một phần cộng đồng AI, NLP và data mining xem lại điều họ đang tin. Mỗi thẻ ghi cả điểm yếu và lời đáp về sau, vì một thách thức nổi tiếng vẫn có thể sai một nửa.

Tài liệu này bổ sung cho [sáu bài trong hướng dẫn problematization](problematization-ai.md). Sáu bài đó dạy cách *kiểm tra một suy luận*. Các thẻ ở đây dạy cách *tạo ra một thách thức*: niềm tin nào, ai giữ, phép thử nào buộc hai cách giải thích phải tách nhau.

**Quy ước**

- **[TG]** là điều tác giả viết hoặc báo cáo, có số trang.
- **[Suy luận]** là cách đọc của người viết thẻ. Tác giả không nói vậy, và không mặc định họ dùng phương pháp của Alvesson & Sandberg.
- **Loại thách thức:** *đo lường* (cách đo làm sai kết luận) hoặc *khái niệm* (cách hiểu đối tượng cần đổi).
- **Giả định bị nhắm** (cho loại đo lường): metric, lối tắt trong dữ liệu, baseline yếu, rò rỉ hoặc benchmark hỏng, khoảng cách từ offline tới quyết định.
- **Lời giải thích đối thủ:** cách hiểu khác cũng khớp với cùng kết quả, và phép thử tách được hai bên.

| Thẻ | Nước đi | Dùng khi bạn nghi |
|---|---|---|
| [1. Gururangan → HANS](#thẻ-1-bỏ-đầu-vào-mà-nhiệm-vụ-bắt-buộc-phải-có) | Bỏ đầu vào bắt buộc | Mô hình đạt điểm cao vì lý do khác |
| [2. Wu & Keogh → TSB-AD](#thẻ-2-giải-benchmark-bằng-cách-tầm-thường-nhất) | Giải bằng cách tầm thường nhất | Benchmark không phân biệt được phương pháp |
| [3. Zeng → PatchTST, iTransformer](#thẻ-3-một-thách-thức-và-hai-lời-đáp) | Trao lợi thế đi kèm cho baseline đơn giản | Phần thắng không đến từ ý tưởng chính |
| [4. Jain & Wallace → Wiegreffe & Pinter](#thẻ-4-hỏi-lại-định-nghĩa-của-từ-đang-tranh-cãi) | Hỏi lại định nghĩa | Hai bên dùng cùng một từ cho hai thứ |

---

## Thẻ 1. Bỏ đầu vào mà nhiệm vụ bắt buộc phải có

**Bài:** [Gururangan và cộng sự (2018), Annotation Artifacts in Natural Language Inference Data](https://aclanthology.org/N18-2017.pdf), NAACL, tr. 107–112
**Loại:** đo lường · **Giả định bị nhắm:** lối tắt trong dữ liệu · **Mảng:** NLP · **Chi phí lặp lại:** thấp (phép thử chính dùng fastText)

| Ô | Nội dung |
|---|---|
| **Niềm tin** | Điểm cao trên SNLI và MultiNLI cho thấy mô hình biết suy luận. |
| **Ai giữ niềm tin** | *Bài này dẫn nguồn yếu:* chỉ nói "recently reported progress" (tr. 107) và "lower than previously perceived" (tr. 110) [TG]. Bài song song [Poliak và cộng sự (2018), tr. 181](https://aclanthology.org/S18-2023.pdf) làm tốt hơn. Họ trích Goldberg (2017), "solving [NLI] perfectly entails human level understanding of language", và Nangia và cộng sự (2017). Họ còn chỉ ra bước nhảy bị ngầm hiểu: thấy điểm cao thì "tempting to claim" rằng hệ thống đã hiểu ngôn ngữ (tr. 180) [TG]. |
| **Manh mối** | Người gán nhãn phải *tự viết* hypothesis cho từng nhãn. Tác giả phỏng đoán cách đặt đề ảnh hưởng tới câu chữ họ chọn (tr. 107) [TG]. Trước đó, ở bài toán ROC story cloze, mô hình chỉ đọc phần kết đã đạt kết quả tốt nhất (tr. 111) [TG]. Poliak nói thẳng cách làm của họ "inspired by" loạt bài đó (tr. 181) [TG]. Với Gururangan, đây chỉ là [Suy luận]. |
| **Điều phải đúng** | Nhãn NLI được định nghĩa bằng quan hệ giữa hai câu. Nếu điểm số đo suy luận, bỏ premise thì điểm phải rơi về gần mức đoán nhãn phổ biến nhất. *Ngoại lệ hợp lệ:* hypothesis có thể tự đúng hoặc sai nhờ kiến thức về thế giới, ví dụ "Paris là thủ đô nước Pháp". Poliak coi đây là loại khác với lối tắt thống kê (tr. 180, 187) [TG]. |
| **Phép thử quyết định** | Chỉ cho đọc hypothesis: SNLI 67,0% so với mức nền 34,3%; MultiNLI 53,9% / 52,3% so với 35,4% / 35,2% (Bảng 2, tr. 108) [TG]. **Kiểm tra độ rộng:** Poliak chạy trên mười bộ dữ liệu và mô hình thiếu premise thắng mức nền ở sáu bộ. Bốn bộ còn lại (DPR, ADD-1, SICK, MPE) thì không: mô hình chỉ đoán nhãn phổ biến nhất (Bảng 2, tr. 184) [TG]. |
| **Bước nối bắt buộc** | Phép thử trên mới cho thấy *dữ liệu có lối tắt*, chưa cho thấy *mô hình mạnh đi lối tắt*. Vì vậy họ chia test thành Easy và Hard theo việc fastText đoán đúng hay sai, rồi chấm lại. Trên SNLI, DIIN đạt 86,5% toàn bộ, 93,4% Easy và 72,7% Hard (Bảng 5, tr. 110) [TG]. |
| **Cơ chế** | Từ phủ định đi với contradiction; từ khái quát như *animal*, *outdoors* đi với entailment (tr. 108–109). Một số mẫu có thể lần về đúng ví dụ trong hướng dẫn gán nhãn (Bảng 3, tr. 109) [TG]. |
| **Lời giải thích đối thủ** | Mẫu Hard đơn giản là khó hơn, với cả người. Gururangan chưa loại được cách hiểu này. HANS loại được nó trên bộ của mình: cùng những câu đó, người làm đúng 76–97% còn mô hình phần lớn dưới 10% (tr. 3431, 3433–3434) [TG]. |
| **Phần được giữ lại** | Mô hình vẫn đúng một phần tập Hard. Từng mẫu dữ liệu không sai; vấn đề nằm ở phân phối (tr. 110) [TG]. |
| **Điểm yếu** | Lọc bỏ mẫu dễ có thể sinh lối tắt mới (tr. 110) [TG]. Tập Hard có thể vốn khó hơn vì lý do khác, nên khoảng cách Easy–Hard không đo thuần mức dựa vào lối tắt [Suy luận]. Một mô hình thiếu premise *không* thắng mức nền cũng chưa chứng minh dữ liệu sạch: có thể mô hình dò quá yếu, hoặc lối tắt nằm ở quan hệ giữa hai câu, như HANS cho thấy [Suy luận]. |
| **Để lại gì** | Tập Hard để chấm kèm test gốc (tr. 111). |
| **Sau đó** | [HANS (McCoy và cộng sự, 2019)](https://aclanthology.org/P19-1334.pdf) đi xa hơn một bậc. Họ *nêu trước* ba lối tắt cú pháp, rồi dựng những câu mà ai dùng lối tắt thì chắc chắn sai (tr. 3429). Bốn mô hình, gồm cả BERT, phần lớn đúng dưới 10% ở các câu đó, trong khi đoán bừa được 50% (tr. 3431). Họ lấp đúng điểm yếu của tập Hard bằng cách đo người: 76% (Mechanical Turk) và 97% (chuyên gia), lỗi không lệch về một nhãn (tr. 3433–3434) [TG]. Thêm khoảng 30.000 mẫu kiểu HANS vào tập train thì phần lớn lỗi mất, nên họ nghiêng về nguyên nhân dữ liệu hơn là kiến trúc. Việc học này chuyển không đều sang mẫu mới (tr. 3433–3434) [TG]. |

**Nước đi mang đi được.** Xác định đầu vào mà *định nghĩa* của nhiệm vụ bắt buộc phải có. Bỏ nó đi. Nếu điểm vẫn cao, kiểm tra tiếp xem mô hình mạnh có dùng cùng lối tắt không. Bước mạnh nhất là của HANS: dựng ca thử mà hai cách giải thích dự đoán *hai kết quả ngược nhau*, rồi đo người trên cùng ca đó.

**Bài học về thời điểm.** Ít nhất ba nhóm công bố cùng ý tưởng trong năm 2018: Gururangan, Poliak và Tsuchiya. Poliak còn dẫn một bài tập môn học tìm ra điều tương tự (tr. 181) [TG]. Khi ý tưởng đã chín, phần khác biệt nằm ở bước nối và độ rộng, không ở phép thử đầu tiên [Suy luận].

**Không dùng khi** đầu vào bị bỏ chỉ là *hữu ích*, không phải *bắt buộc*. Khi đó điểm cao chẳng chứng minh gì.

**Câu hỏi cho bạn.** Trong bài toán của bạn, đầu vào nào nếu thiếu thì một chuyên gia cũng phải chịu thua? Đã ai chạy mô hình không có nó chưa?

---

## Thẻ 2. Giải benchmark bằng cách tầm thường nhất

**Bài:** [Wu & Keogh, Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress](https://arxiv.org/pdf/2009.13807), IEEE TKDE 35(3), 2421–2429. Số trang dưới đây theo bản arXiv.
**Loại:** đo lường · **Giả định bị nhắm:** benchmark hỏng · **Mảng:** data mining · **Chi phí lặp lại:** thấp

| Ô | Nội dung |
|---|---|
| **Niềm tin** | Làm tốt trên benchmark công khai là đủ để coi một thuật toán phát hiện bất thường là hữu ích. |
| **Ai giữ niềm tin** | *Dẫn nguồn mạnh:* gọi đây là "strong implicit assumption", rồi trích hai bài nói thẳng ra. Một bài viết Yahoo A1 là "undoubtedly a good time-series dataset" để kiểm tra hiệu quả chung. Sau đó họ nói chưa thấy ai xem xét giả định này một cách phê phán (tr. 2) [TG]. |
| **Manh mối** | Chỉ cần vẽ dữ liệu ra: cả bốn lỗi đều "readily visually apparent", trong khi nhiều bài hầu như không vẽ chuỗi nào (tr. 8) [TG]. |
| **Điều phải đúng** | Nếu benchmark phân biệt được thuật toán tốt với thuật toán kém, một biểu thức một dòng không được giải nổi phần lớn benchmark. |
| **Phép thử quyết định** | Đặt định nghĩa kiểm tra được *trước*: "tầm thường" là giải được bằng một dòng MATLAB cơ bản (tr. 2). Kết quả trên Yahoo: 316/367 chuỗi, tức 86,1%. Riêng 193 chuỗi chỉ cần một ngưỡng (Bảng 1, tr. 4) [TG]. |
| **Các lỗi khác** | Mật độ bất thường phi thực tế, nhãn sai, bất thường dồn về cuối chuỗi (tr. 4–6) [TG]. |
| **Chặn phản bác** | Trả lời sẵn từng câu: one-liner cũng có tham số, chọn chiều dễ, chọn bài dễ (tr. 3) [TG]. |
| **Lời giải thích đối thủ** | Một dòng giải được là nhờ tham số dò theo đáp án của từng chuỗi, không phải vì chuỗi tầm thường. Bài chưa loại hẳn cách hiểu này. Phép thử tách được: cố định tham số trên phần train, rồi chấm một lần trên test [Suy luận]. |
| **Phần được giữ lại** | Giải được bằng một dòng *không* có nghĩa các bài gốc vô giá trị, và đây không phải lời chê người tạo dữ liệu (tr. 2) [TG]. |
| **Điểm yếu** | Các tham số k, c, b được dò *riêng cho từng chuỗi* sao cho giải được chuỗi đó (tr. 3–4). Tác giả thừa nhận có "magic numbers" (tr. 2) [TG]. Vì vậy 86,1% cho thấy tín hiệu tách được rất đơn giản, không phải độ chính xác của một bộ phát hiện chạy mù [Suy luận]. Hai bài về Discord mà họ dẫn làm phương pháp đối chiếu ([19], [21]) đều có Keogh là đồng tác giả; nên đọc phần so sánh đó thận trọng [Suy luận]. |
| **Để lại gì** | UCR Anomaly Archive, mỗi chuỗi test có đúng một bất thường (tr. 6–7). |
| **Sau đó** | *Được tiếp nhận:* [Sarfraz và cộng sự (ICML 2024), tr. 6](https://arxiv.org/pdf/2405.02678) dựa vào bài này để chuyển SMAP và MSL xuống phụ lục. Họ chuyển mũi nhọn sang *metric*: khi chấm theo point-adjust, dự đoán ngẫu nhiên đạt F1 0,963 trên SWaT, cao hơn mọi mô hình; chấm F1 thường thì chỉ còn 0,218 (Bảng 2, tr. 7) [TG]. *Bị sửa tiếp:* [TSB-AD (NeurIPS 2024)](https://proceedings.neurips.cc/paper_files/paper/2024/file/c3f3c690b7a99fba16d0efd35cb83b2c-Paper-Datasets_and_Benchmarks_Track.pdf) nói cần xử lý thiên lệch trong chính UCR (tr. 3) và ghi rằng phần lớn bất thường ở đó là nhân tạo (tr. 20). *Bị phản đối ở điểm gốc:* họ cho rằng quá dễ chưa hẳn là lý do để loại một bộ dữ liệu, vì điều đáng lo là mô hình phức tạp vẫn thất bại ngay cả ở ca dễ (tr. 2). Họ giữ lại 259/367 chuỗi Yahoo và 28/58 chuỗi NAB (Bảng 2, tr. 19) [TG]. |
| **Đừng chép nguyên các bài sau** | (1) Sarfraz chọn ngưỡng tốt nhất *trên test* và tự nhận không hài lòng với cách này (tr. 6). Họ nói AUPRC sát thực tế hơn, nhưng theo AUPRC trên SWaT, PCA (0,744) thua GDN (0,762) và TranAD (0,759). Ở ba cấu hình còn lại PCA vẫn đứng đầu (Bảng 9, tr. 16) [TG]. (2) "Đơn giản thắng phức tạp" không đúng mọi nơi: ở phần đa biến của TSB-AD, CNN và OmniAnomaly đứng nhất nhì, PCA thứ ba, điểm trung bình làm tròn đều 0,31 (Hình 7, tr. 9; Bảng 5, tr. 26) [TG]; phần chữ ở tr. 9 lại ghi CNN và OmniAnomaly hạng nhì và ba, nên khi trích hãy dẫn hình hoặc bảng. (3) TSB-AD lọc dữ liệu một phần dựa vào việc có bộ phát hiện nào tìm ra bất thường (tr. 5, 21) [TG]; cách này có thể thiên về các ca mà phương pháp hiện có giải được. Metric họ chọn (VUS-PR) và phương pháp đứng nhì (KShapeAD) đều dựa trên công trình trước của Paparrizos, đồng tác giả bài này [Suy luận]. |

**Nước đi mang đi được.** Viết định nghĩa "quá dễ" trước khi thử, rồi cố giải benchmark bằng công cụ yếu nhất thoả định nghĩa đó.

**Không dùng khi** bạn phải nhìn nhãn test để chỉnh cách giải mà không nói ra. Muốn mạnh hơn bài gốc, hãy chọn ngưỡng trên phần train rồi mới chấm.

**Câu hỏi cho bạn.** Bạn đã tự nhìn 50 mẫu ngẫu nhiên trong benchmark mình định dùng chưa? Có quy tắc một dòng nào giải được phần lớn không?

---

## Thẻ 3. Một thách thức và hai lời đáp

**Thách thức:** [Zeng và cộng sự, Are Transformers Effective for Time Series Forecasting?](https://arxiv.org/pdf/2205.13504), AAAI 2023. Số trang theo arXiv v3.
**Lời đáp A:** [PatchTST, Nie và cộng sự, ICLR 2023](https://arxiv.org/pdf/2211.14730)
**Lời đáp B:** [iTransformer, Liu và cộng sự, ICLR 2024](https://arxiv.org/pdf/2310.06625)
**Loại:** bắt đầu là đo lường, kết thúc ở khái niệm · **Giả định bị nhắm:** baseline yếu · **Mảng:** ML, data mining · **Chi phí lặp lại:** trung bình

### Thách thức

| Ô | Nội dung |
|---|---|
| **Niềm tin** | Transformer hiệu quả cho dự báo chuỗi thời gian dài hạn. |
| **Ai giữ niềm tin** | *Dẫn nguồn khá:* liệt kê sáu mô hình kèm nơi công bố, có cả một bài đạt giải tại AAAI (tr. 1) [TG]. Đây là bằng chứng về mức phổ biến, không phải câu trích phát biểu niềm tin. |
| **Manh mối** | (1) Self-attention không phân biệt thứ tự, trong khi thứ tự là cốt lõi của chuỗi thời gian (tr. 1). (2) Các baseline không phải Transformer đều dự báo *lặp từng bước*, dễ tích luỹ sai số. Phần thắng có thể đến từ cách dự báo *trực tiếp nhiều bước*, không phải từ attention (tr. 2, 4) [TG]. |
| **Điều phải đúng** | Nếu attention thật sự khai thác thời gian thì: (a) phải hơn một lớp tuyến tính cùng cách dự báo; (b) xáo trộn đầu vào phải làm hỏng dự báo; (c) nhìn lại xa hơn phải có ích. |
| **Phép thử quyết định** | (a) Linear tốt hơn trên chín bộ dữ liệu (Bảng 2, tr. 5). (b) Trên Exchange, xáo trộn làm Linear kém đi 27,26%, còn ba Transformer đổi chưa tới 0,2% (Bảng 5, tr. 7). (c) Lỗi của Transformer không giảm khi cửa sổ dài hơn (Hình 4, tr. 6) [TG]. |
| **Lời giải thích đối thủ** | Transformer thua vì cửa sổ ngắn hoặc vì trộn các kênh, không phải vì attention. Zeng chưa tách hai yếu tố này; PatchTST có số liệu cho cả hai (xem bên dưới) [Suy luận]. |
| **Phần được giữ lại** | Chỉ kết luận cho "the existing LTSF benchmarks" (tr. 2). Đóng góp là câu hỏi, không phải mô hình tuyến tính (tr. 8) [TG]. |
| **Điểm yếu** | Bảng 2 cho Linear nhìn lại 336 bước nhưng Transformer chỉ 96. Lý do có nêu: Transformer dễ overfit khi cửa sổ dài. Song thiết lập này chỉ được ghi ở phụ lục (tr. 9) [TG]. **Biến gây nhiễu chưa tách:** Linear dùng chung trọng số cho mọi biến và không trộn các biến với nhau (tr. 4) [TG], còn các Transformer được so thì có trộn. Vậy hai bên khác nhau cả ở attention, cửa sổ lẫn cách xử lý kênh; Bảng 2 không cho biết yếu tố nào tạo ra khoảng cách [Suy luận]. Bằng chứng (b) không đều: trên ETTh1, xáo trộn làm FEDformer kém đi 73,28% và Autoformer 56,91%, nên hai mô hình này *có* dùng thứ tự (tr. 7) [TG]. |

### Hai lời đáp

| | PatchTST | iTransformer |
|---|---|---|
| **Chấp nhận** | Channel-independence đã hiệu quả với mô hình tuyến tính (tr. 2) | Áp attention lên trục thời gian là không phù hợp (tr. 2) |
| **Bác bỏ** | Rằng Transformer nói chung không hữu ích | "it is not that Transformer is ineffective […] but rather it is improperly used" (tr. 2) |
| **Đổi gì** | Mỗi token là một *đoạn* thời gian, xử lý từng kênh riêng | Mỗi token là *cả chuỗi của một biến*; attention học quan hệ giữa các biến |
| **Trộn các biến?** | Không. Trộn dễ overfit và cần nhiều dữ liệu hơn (tr. 21) | Có. Đó chính là việc giao cho attention |
| **Xử lý cửa sổ** | Nói rõ chênh lệch 96/336 có thể khiến baseline bị đánh giá thấp. Chạy lại ba Transformer với sáu cửa sổ và lấy kết quả tốt nhất (tr. 6, 13). Ở cùng 336 bước, PatchTST/42 có MSE thấp hơn DLinear ở 30/32 ô (Bảng 3, tr. 7) | Cố định 96 bước cho mọi mô hình ở Bảng 1 (tr. 6) |

**Yếu tố nào thật sự tạo ra khác biệt?** PatchTST có bảng ablation trả lời đúng câu Zeng bỏ ngỏ. MSE trên Traffic, trung bình ba độ dài 96, 192 và 336 (tự tính từ Bảng 7, tr. 9; cột 720 thiếu số vì hết bộ nhớ):

| Cấu hình | MSE |
|---|---|
| Cả hai thay đổi | 0,383 |
| Chỉ tách kênh | 0,410 |
| Chỉ chia đoạn | 0,619 |
| FEDformer | 0,598 |

Trên Traffic, tách kênh tạo ra phần lớn cải thiện; chia đoạn một mình không hơn FEDformer. Electricity cho cùng hình ảnh, còn trên Weather các khoảng cách nhỏ hơn nhiều. Mà tách kênh là thứ mô hình tuyến tính của Zeng *đã có sẵn*. Vậy một phần khoảng cách Zeng báo cáo có thể đến từ việc trộn kênh, không phải từ attention [Suy luận]. Có hai dấu hiệu nữa. Thêm tách kênh vào Informer làm lỗi trên Weather giảm mạnh, từ 0,300 xuống 0,174 ở độ dài 96. Nhưng trên Traffic và ILI, cách này gần như không giúp hoặc làm kém đi (Bảng 15, tr. 22) [TG]. Tên bài nhấn vào chia đoạn, trong khi bảng số lại nghiêng về tách kênh.

**Cửa sổ quan trọng đến đâu?** MSE trung bình của DLinear qua bốn độ dài dự báo:

| Bộ dữ liệu | DLinear, 336 bước (Zeng) | DLinear, 96 bước (iTransformer) | iTransformer, 96 bước |
|---|---|---|---|
| Electricity | 0,166 | 0,212 | 0,178 |
| Weather | 0,246 | 0,265 | 0,258 |
| Traffic | 0,434 | 0,625 | 0,428 |
| Exchange | 0,296 | 0,354 | 0,360 |

Cột 336 là trung bình tự tính từ Bảng 2 của Zeng; hai cột còn lại lấy từ Bảng 1 của iTransformer. Trên Electricity và Weather, DLinear thua khi dùng 96 bước, nhưng con số ở 336 bước lại thấp hơn của iTransformer ở 96 bước. **Đây không phải so sánh công bằng:** hai bài chạy riêng, và iTransformer cũng cải thiện khi cửa sổ dài hơn (Hình 6, tr. 8). Bảng chỉ cho thấy lựa chọn cửa sổ đủ lớn để đổi thứ hạng. PatchTST chủ động không đưa Exchange vào benchmark, vì chỉ cần lặp lại giá trị cuối đã ngang kết quả tốt nhất (tr. 13) [TG].

**Điểm yếu của lời đáp A.** PatchTST không so với ARIMA, LSTM hay TCN, với lý do các bài Informer và Autoformer đã cho thấy chúng kém Transformer (tr. 13) [TG]. Đó lại chính là loại so sánh mà Zeng vừa đặt nghi vấn [Suy luận].

**Nước đi mang đi được.**
1. *Khi thách thức:* tìm một yếu tố luôn đi kèm phương pháp mới mà baseline không có. Trao yếu tố đó cho một baseline thật đơn giản. Sau đó liệt kê *mọi* điểm khác còn lại giữa hai bên và tách từng cái; Zeng dừng trước bước này.
2. *Khi đáp lại:* chấp nhận phần đúng, rồi chuyển câu hỏi từ "X có hiệu quả không?" sang "X đang được đặt sai chỗ nào?". Đây là lúc tranh luận từ đo lường thành khái niệm [Suy luận].
3. *Khi so sánh:* báo cáo cả hai cách, cùng một thiết lập và mỗi mô hình ở thiết lập tốt nhất của nó, chọn trên validation.

**Không dùng khi** baseline đơn giản được hưởng một lợi thế khác mà bạn chưa công bố.

**Câu hỏi cho bạn.** Phương pháp mới trong mảng của bạn thắng nhờ ý tưởng chính, hay nhờ thứ đi kèm? Bạn tách hai điều đó bằng phép thử nào?

---

## Thẻ 4. Hỏi lại định nghĩa của từ đang tranh cãi

**Thách thức:** [Jain & Wallace, Attention is not Explanation](https://aclanthology.org/N19-1357.pdf), NAACL 2019, tr. 3543–3556 (J&W)
**Lời đáp:** [Wiegreffe & Pinter, Attention is not not Explanation](https://aclanthology.org/D19-1002.pdf), EMNLP 2019, tr. 11–20 (W&P)
**Loại:** khái niệm · **Mảng:** NLP, XAI · **Chi phí lặp lại:** thấp tới trung bình (BiLSTM trên các bộ phân loại nhỏ)

### Thách thức

| Ô | Nội dung |
|---|---|
| **Niềm tin** | Từ được attention gán trọng số cao là từ chịu trách nhiệm cho dự đoán. |
| **Ai giữ niềm tin** | *Dẫn nguồn mạnh:* trích Li và cộng sự (2016), "Attention provides an important way to explain the workings of neural models", kèm năm bài khác. Chú thích 1 thừa nhận một trong hai tác giả cũng từng trình bày attention như vậy (tr. 3543) [TG]. |
| **Manh mối** | Niềm tin này thường chỉ được ngầm nói, và theo họ biết thì chưa ai kiểm tra chính thức (tr. 3543) [TG]. |
| **Điều phải đúng** | (i) Attention phải tương quan với các thước đo tầm quan trọng khác. (ii) Đổi attention thì dự đoán phải đổi theo (tr. 3543) [TG]. |
| **Phép thử quyết định** | (i) Với BiLSTM trên SST, Kendall τ trung bình giữa attention và gradient là 0,34 / 0,36 cho hai lớp (Bảng 2, tr. 3546). (ii) Giữ nguyên phần còn lại của mô hình, họ tìm được phân phối attention rất khác mà đầu ra lệch không quá 0,01 với bài phân loại (tr. 3548–3549) [TG]. |
| **Cơ chế** | Khi thay BiLSTM bằng trung bình embedding, τ trên SST tăng lên 0,61 / 0,60 (Bảng 2) [TG]. Điều này gợi ý encoder đã trộn ngữ cảnh vào từng vị trí, nên trọng số ở một vị trí không còn chỉ nói về từ đó [Suy luận]. |
| **Phần được giữ lại** | Không coi gradient là sự thật gốc; kết luận giới hạn ở encoder RNN và bài toán có đầu ra không cấu trúc. Với lớp dương của Diabetes, đổi attention *có* làm đổi dự đoán (tr. 3548–3549, 3551) [TG]. |
| **Điểm yếu** | Tác giả tự nêu: các trọng số đối kháng có thể khó xảy ra dưới tham số của chính mô-đun attention, và có thể tồn tại nhiều lời giải thích cùng hợp lý (tr. 3551) [TG]. Đây đúng là hai chỗ W&P đánh vào. |

### Lời đáp

| Ô | Nội dung |
|---|---|
| **Chấp nhận** | Phần tương quan là "convincing" (tr. 13). Phân phối đối kháng có tồn tại cho một số bài phân loại (tr. 19) [TG]. |
| **Bác bỏ** | (1) Attention được dùng làm *một* lời giải thích, không phải lời giải thích *duy nhất*, nên có phương án khác chưa phải là phản chứng. (2) Tách trọng số khỏi phần mô hình sinh ra nó, rồi tối ưu riêng cho từng mẫu, là cho quá nhiều tự do (tr. 13–14) [TG]. |
| **Câu hỏi được đổi** | Từ "attention có phải lời giải thích không?" sang "lời giải thích theo nghĩa nào: *hợp lý với người đọc* hay *trung thực với mô hình*?" (tr. 18–19) [TG]. |
| **Phép thử 1: có cần attention không?** | Đóng băng attention ở mức đều nhau. Trên AgNews, F1 chỉ từ 0,964 xuống 0,960; trên 20News từ 0,942 xuống 0,934 (Bảng 2, tr. 14). Họ bỏ hai bộ này: "attention is not explanation if you don't need it" (tr. 15) [TG]. |
| **Phép thử 2: dao động bao nhiêu là bình thường?** | Huấn luyện tám mô hình với seed khác nhau để có mức nền. Trên Diabetes, lớp âm vốn đã dao động nhiều chỉ do seed, nên kết quả đối kháng ở đó bớt ấn tượng (tr. 15) [TG]. |
| **Phép thử 3: đối thủ có mang thông tin không?** | Huấn luyện một mô hình đối kháng nhất quán trên mọi mẫu, rồi dùng trọng số của nó dẫn đường cho một MLP. Trên IMDb, F1 là 0,905 với trọng số gốc, 0,863 với trọng số đều và 0,700 với trọng số đối kháng. Trên Anemia thì không tách được: 0,931 so với 0,932 (Bảng 3, tr. 16). Tác giả giải thích ngoại lệ này ở chú thích 8 (tr. 17) [TG]. |
| **Lời giải thích đối thủ** | J&W tìm được phân phối khác chỉ vì họ được tối ưu tự do cho từng mẫu. Phép thử tách hai bên là đối thủ *huấn luyện được*: vẫn tìm được, nhưng kém cực đoan hơn (tr. 12, 17–18) [TG]. |
| **Điểm yếu** | Đa số đường cong của chính W&P vẫn ủng hộ việc attention dễ bị thao túng, và SST gần như không tốn gì khi đổi attention (tr. 18) [TG]. Trọng số hữu ích cho một MLP khác chưa chứng minh nó trung thực với mô hình gốc [Suy luận]. Họ không đo người, dù nói rằng muốn đánh giá tính hợp lý thì cần đo người (tr. 18) [TG]. |

**Đọc kết quả sao cho đúng.** Tên hai bài nghe như trái ngược, nhưng W&P không kết luận attention *là* lời giải thích. Họ nói câu trả lời tuỳ vào định nghĩa, và người tìm *một lời giải thích trung thực duy nhất* vẫn nên thận trọng (tr. 19) [TG]. Trích bài này như bằng chứng rằng "attention giải thích được mô hình" là trích sai.

**Nước đi mang đi được.**
1. *Khi thách thức:* viết ra những tính chất mà từ khoá phải có nếu niềm tin đúng, rồi kiểm tra từng tính chất.
2. *Khi đáp lại:* hỏi tính chất nào thuộc về định nghĩa, tính chất nào do người thách thức thêm vào.
3. *Luôn có mức nền dao động.* Trước khi nói "lời giải thích này không ổn định", hãy đo nó dao động bao nhiêu khi chỉ đổi seed.

**Không dùng khi** định nghĩa mới chỉ để cứu kết luận cũ. Nếu đổi định nghĩa mà không có phép thử nào cho kết quả khác, đó là tranh luận về từ ngữ.

**Câu hỏi cho bạn.** Từ khoá trong đề tài của bạn (ví dụ "ổn định", "giải thích được", "công bằng") có mấy nghĩa đang được dùng? Phép thử của bạn kiểm tra nghĩa nào?

---

## So sánh nhanh

| | Dẫn nguồn niềm tin | Phép thử | Có cơ chế | Giữ phần đúng | Số phận về sau |
|---|---|---|---|---|---|
| Thẻ 1 | Yếu | Rất gọn | Có, rõ | Có | Được mở rộng, phép thử được làm chặt hơn |
| Thẻ 2 | Mạnh | Gọn, nhưng dò ngưỡng theo từng chuỗi | Một phần | Có | Được tiếp nhận; giải pháp bị sửa, tiêu chí "quá dễ thì loại" bị phản đối |
| Thẻ 3 | Khá | Nhiều phép thử, không đều | Có | Có | Bị đáp lại; ablation của bài sau lộ ra biến gây nhiễu |
| Thẻ 4 | Mạnh | Gọn, nhưng quá nhiều tự do cho từng mẫu | Gợi ý | Có | Bị đáp lại bằng cách làm rõ định nghĩa; phần tương quan vẫn đứng vững |

Không bài nào mạnh ở mọi ô. Một đề tài tốt có thể ghép cách dẫn nguồn của Thẻ 2, bước nối của Thẻ 1, cách nhượng bộ của Thẻ 3 và mức nền dao động của Thẻ 4.

## Dùng thẻ cho đề tài của bạn

1. Chọn thẻ có *nước đi* gần với điều bạn nghi, không phải thẻ cùng chủ đề.
2. Điền đủ các ô cho đề tài của bạn. Ô nào phải bịa thì để trống và ghi việc cần đọc.
3. Viết lời giải thích đối thủ *trước* phép thử. Nếu phép thử không tách được hai bên, đổi phép thử.
4. Đọc lại ô "Không dùng khi". Mượn nước đi mà không thoả điều kiện của nó là lỗi hay gặp nhất [Suy luận].

Thẻ là ví dụ về cách lập luận. Nó không chứng minh đề tài của bạn còn mới: bước đó vẫn cần một lần tìm kiếm có ghi lại.

## Mức độ đã đọc

- **Phần thân và phụ lục:** Poliak, HANS, PatchTST, Sarfraz, TSB-AD.
- **Phần thân:** Gururangan, Wu & Keogh, Zeng, iTransformer, Jain & Wallace, Wiegreffe & Pinter. Chưa đọc hết phụ lục của Zeng và iTransformer; chưa đọc phụ lục của hai bài trong Thẻ 4.
- **Hình:** đã xem trực tiếp Hình 2 của PatchTST và Hình 7 của TSB-AD. Các hình khác đọc qua chú thích và phần chữ.
- **Trích lại qua bài khác:** Goldberg (2017), Nangia (2017) và Tsuchiya (2018) qua Poliak; các câu về Yahoo qua Wu & Keogh; Li (2016) qua Jain & Wallace. Hãy mở bài gốc trước khi trích những câu này.
- **Phiên bản:** W&P phản hồi bản arXiv v3 của J&W, đăng sau hội nghị (W&P, tr. 11, chú thích 1). Thẻ 4 đọc bản NAACL, nên có thể v3 đã sửa một phần những điểm bị nêu.
- Chưa chạy lại mã của bài nào.
