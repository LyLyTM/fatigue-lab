# fatigue-lab

Kiểm chứng số học chính xác (Fraction) con số trong abstract
"Data Poisoning That Accelerates Hardware Fatigue in Data-Centric
Robot Learning" (arXiv:2612.46278, Jian Kim, Sinjae Kang, JaeHyeok
Doo, Kimin Lee, nộp 29/12/2026). Chỉ đọc abstract chính thức nên
không chạy robot/policy/đầu độc gốc; lab tính xem con số in ra tự
hàm ý điều gì và phần nào chỉ có tính từ, không có số.

## Abstract nói gì

Pipeline học robot dựa vào dữ liệu demonstration quy mô lớn gom từ
nhiều nguồn, và thành công tác vụ thường là tiêu chí chính để kiểm
tra/lọc dữ liệu. Nhưng demonstration thành công vẫn có thể mã hoá
kiểu thực thi tốn kém về vật lý. Bài này giới thiệu Fatigue
Injection: nhiễu nhỏ, có cấu trúc, chèn vào demonstration thành
công lúc thu thập, nhắm vào chi phí thực thi vật lý chứ không phải
hành vi tác vụ. Gánh nặng được đo bằng cumulative fatigue damage và
operating energy. Trên tác vụ manipulation mô phỏng và thật, policy
huấn luyện trên dữ liệu đầu độc đạt tỉ lệ thành công tương đương
baseline sạch nhưng fatigue damage cao hơn hẳn, **vượt 100 lần**
policy sạch ở mức thành công được giữ nguyên. Hiệu ứng tồn tại khi
đầu độc một phần và trên nhiều kiến trúc policy, chỉ được giảm một
phần bởi smoothing lúc suy luận và chỉ được phát hiện một phần bởi
baseline kiểm tra dữ liệu thông thường.

Abstract không in: tỉ lệ thành công cụ thể (sạch/đầu độc), số tác
vụ/episode, tỉ lệ đầu độc "một phần" là bao nhiêu, số/tên kiến trúc,
tỉ lệ năng lượng, mô hình fatigue (đường S-N, số mũ, giới hạn bền),
damage tuyệt đối, độ phân tán, tỉ lệ phát hiện của baseline kiểm
tra, mức giảm của smoothing, hay >100x là giá trị lớn nhất, trung
bình hay điển hình trên các thiết lập.

## Phát hiện

- **Một con số duy nhất, và nó là cận dưới.** Toàn abstract chỉ có
  một số: damage >100x. Phần dư là >99x damage sạch; damage sạch
  chiếm <1% damage đầu độc. Với ngân sách damage tích luỹ cố định
  (cộng dồn tuyến tính kiểu Miner), tuổi thọ tính theo episode còn
  <1% của policy sạch. Nhưng ">100x" không nói là max trên các
  thiết lập, trung bình, hay mọi thiết lập đều vượt — ba cách đọc
  cho ba mức nghiêm trọng khác nhau, và abstract không phân biệt.
- **"Tương đương" không có dung sai.** Damage mỗi lần thành công
  bằng ratio × (success sạch / success đầu độc). Success bằng nhau
  giữ nguyên >100x; tụt 90%→85% (vẫn có thể gọi là "tương đương"
  tuỳ người đọc) đẩy lên 1800/17 ≈ 105,9x; ngay cả khi success
  *tăng* 80%→90% vẫn còn 800/9 ≈ 88,9x. Không có tỉ lệ thành công
  nào được in nên không kiểm được "giữ nguyên" chặt tới đâu.
- **Đầu độc một phần: ngưỡng rất thấp trong mô hình đồ chơi, nhưng
  p thật không in.** Nếu trộn tuyến tính (tỉ lệ p demonstration bị
  đầu độc cho ratio 1 + p·99), p = 1/99 ≈ 1,01% đã đủ gấp đôi
  damage, p = 1/11 ≈ 9,09% cho 10x, p = 1% cho 199/100 ≈ 1,99x.
  Abstract chỉ nói hiệu ứng "tồn tại" khi đầu độc một phần — không
  p, không ratio tại p đó — nên không biết đường cong thật dốc hơn
  hay thoải hơn đường thẳng đồ chơi này.
- **"Nhiễu nhỏ" phải khuếch đại ở đâu đó.** Theo đồ chơi S-N
  (damage/chu kỳ ∝ biên độ^k), damage 100x cần biên độ tải x4,64
  (k=3), x3,16 (k=4) hay x2,51 (k=5); nếu biên độ giữ nguyên thì số
  chu kỳ tải phải tăng trọn 100x. Nhiễu "nhỏ" trong dữ liệu vì vậy
  phải biến thành dao động/va đập/chu kỳ phụ lớn hơn nhiều trong
  thực thi, hoặc mô hình fatigue của bài dùng số mũ/ngưỡng khác —
  abstract không nêu mô hình nên không đối chiếu được cơ chế.
- **Năng lượng chỉ có tính từ.** "Substantially higher" không kèm
  tỉ lệ: energy ratio 1,2x và 20x đều khớp câu chữ, nhưng ý nghĩa
  vận hành (chi phí điện, nhiệt, pin) khác nhau hoàn toàn. Hai chỉ
  số phần cứng được hứa, một chỉ số có số.
- **Cổng lọc theo thành công mù theo cấu trúc.** Bất kỳ ngưỡng
  success nào dữ liệu sạch qua được thì dữ liệu đầu độc có success
  tương đương cũng qua, bất kể damage — đó chính là điểm mù bài
  nêu, và nó đúng theo định nghĩa của cổng, không cần thực nghiệm.
  Phần cần số là hai "một phần" còn lại: smoothing giảm damage
  còn bao nhiêu lần, baseline kiểm tra phát hiện được bao nhiêu
  phần trăm — cả hai đều không có tỉ lệ, nên không biết phòng thủ
  hiện có thiếu 10% hay thiếu 99%.
- **Quy mô đội robot (đồ chơi).** 50 robot, tuổi thọ sạch 20.000
  episode/robot: kỳ vọng thay khớp 50 lần trong một vòng đời sạch,
  thành >5.000 lần ở cận 100x. Con số đồ chơi này chỉ nhân cận
  dưới đã in; nó cho thấy vì sao tỉ lệ theo episode, không phải
  theo lần thành công, là đơn vị quyết định chi phí bảo trì.

## Chạy

```bash
python3 -m unittest test_fatigue_lab -v
python3 benchmark.py
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact-arithmetic (Fraction) audit of the single number printed in
the abstract of arXiv:2612.46278 (Fatigue Injection): poisoned-data
policies exceed 100x the cumulative fatigue damage of clean policies
at preserved success. The lab derives what that bound implies
(>99x excess damage, <1% lifetime under a fixed damage budget,
~106x damage per success if success slips 90%→85%), shows under a
linear-mixing toy that ~1% poisoned demonstrations would already
double damage, and notes what the abstract leaves unquantified:
success rates, partial-poisoning fraction, energy ratio, fatigue
model, detection/mitigation rates, and whether >100x is a max, a
mean, or holds everywhere. Abstract only; no original code was run.
