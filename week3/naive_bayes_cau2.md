# Naive Bayes – Câu 2 (hỗn hợp rời rạc + liên tục)

Tài liệu này hướng dẫn tính tay Naive Bayes cho bộ dữ liệu 14 dòng dưới đây, với thuộc tính rời rạc (`Outlook`, `Windy`) và liên tục (`Temperature`, `Humidity`).

---

## Bảng dữ liệu (14 dòng)

|  #  | Outlook  | Temperature | Humidity | Windy | Play |
| :-: | :------- | ----------: | -------: | :---: | :--: |
|  1  | sunny    |          85 |       85 | false |  no  |
|  2  | sunny    |          80 |       90 | true  |  no  |
|  3  | overcast |          83 |       78 | false | yes  |
|  4  | rain     |          70 |       96 | false | yes  |
|  5  | rain     |          68 |       80 | false | yes  |
|  6  | rain     |          65 |       70 | true  |  no  |
|  7  | overcast |          64 |       65 | true  | yes  |
|  8  | sunny    |          72 |       95 | false |  no  |
|  9  | sunny    |          69 |       70 | false | yes  |
| 10  | rain     |          75 |       80 | false | yes  |
| 11  | sunny    |          75 |       70 | true  | yes  |
| 12  | overcast |          72 |       90 | true  | yes  |
| 13  | overcast |          81 |       75 | false | yes  |
| 14  | rain     |          71 |       80 | true  |  no  |

---

## (a) Prior và Likelihood cho từng thuộc tính

### Priors (tỷ lệ lớp)

- Tổng `Yes` = 9, tổng `No` = 5, tổng mẫu = 14.
- \(P(\text{Yes}) = 9/14 \approx 0.6429\)
- \(P(\text{No}) = 5/14 \approx 0.3571\)

### Thuộc tính rời rạc (đếm theo lớp → xác suất)

| Outlook  | Yes |  No | \(P(\cdot\mid\text{Yes})\) | \(P(\cdot\mid\text{No})\) |
| :------- | --: | --: | -------------------------: | ------------------------: |
| sunny    |   2 |   3 |                        2/9 |                       3/5 |
| overcast |   4 |   0 |                        4/9 |                       0/5 |
| rain     |   3 |   2 |                        3/9 |                       2/5 |

| Windy | Yes |  No | \(P(\cdot\mid\text{Yes})\) | \(P(\cdot\mid\text{No})\) |
| :---- | --: | --: | -------------------------: | ------------------------: |
| true  |   3 |   3 |                        3/9 |                       3/5 |
| false |   6 |   2 |                        6/9 |                       2/5 |

### Thuộc tính liên tục (Gaussian theo lớp, ML estimates)

Dùng ước lượng ML (chia cho \(N_c\), không phải \(N_c-1\)). Với mỗi lớp \(c\):

- Trung bình: \(\mu*{j,c} = \frac{1}{N_c}\sum x*{j}\)
- Phương sai: \(\sigma^2*{j,c} = \frac{1}{N_c}\sum (x_j - \mu*{j,c})^2\)
- Mật độ Gaussian: \(\mathcal{N}(x;\mu,\sigma^2) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\Big(-\frac{(x-\mu)^2}{2\sigma^2}\Big)\)

Tham số (làm tròn 3 chữ số thập phân):

- Lớp Yes (\(N\_{\text{Yes}}=9\)):
  - Temperature: \(\mu=73.000\), \(\sigma^2=33.778\)
  - Humidity: \(\mu=78.222\), \(\sigma^2=86.840\)
- Lớp No (\(N\_{\text{No}}=5\)):
  - Temperature: \(\mu=74.600\), \(\sigma^2=49.840\)
  - Humidity: \(\mu=84.000\), \(\sigma^2=74.000\)

---

## (b) Phân lớp mẫu: (Outlook = sunny, Temperature = 66, Humidity = 90, Windy = true)

Naive Bayes (chưa chuẩn hoá):

$$
S_c \propto P(c)\,P(\text{Outlook}=\text{sunny}\mid c)\,P(\text{Windy}=\text{true}\mid c)\,\mathcal{N}(66;\mu_{T,c},\sigma^2_{T,c})\,\mathcal{N}(90;\mu_{H,c},\sigma^2_{H,c}).
$$

- Hệ số rời rạc × prior:

  - Yes: \((9/14)\cdot(2/9)\cdot(3/9)=1/21\approx 0.047619\)
  - No: \((5/14)\cdot(3/5)\cdot(3/5)=9/70\approx 0.128571\)

- Hệ số Gaussian (đã thay số):

  - Yes: \(\mathcal{N}(66;73.000,33.778)\approx 0.03326\), \(\mathcal{N}(90;78.222,86.840)\approx 0.01927\)
  - No: \(\mathcal{N}(66;74.600,49.840)\approx 0.02695\), \(\mathcal{N}(90;84.000,74.000)\approx 0.03637\)

- Tích điểm số (chưa chuẩn hoá):
  - Yes: \(S\_{\text{Yes}} \approx (1/21)\cdot 0.03326\cdot 0.01927 \approx 3.05\times10^{-5}\)
  - No: \(S\_{\text{No}} \approx (9/70)\cdot 0.02695\cdot 0.03637 \approx 1.27\times10^{-4}\)

Kết luận (MAP): \(\textbf{No}\), vì \(S*{\text{No}} > S*{\text{Yes}}\).

---

## Ghi chú: Laplace smoothing cho thuộc tính rời rạc

Nếu một xác suất rời rạc bằng 0 (ví dụ \(P(\text{Overcast}\mid \text{No})=0\)), tích có thể về 0. Có thể dùng add-1 smoothing cho thuộc tính có \(V\) giá trị và \(N_c\) mẫu lớp \(c\):

$$
P(x_i=v\mid c) = \frac{\operatorname{count}(v,c)+1}{N_c+V}.
$$

Trong bài này, mẫu truy vấn không rơi vào giá trị có xác suất 0, nên không cần smoothing để tính (b).
