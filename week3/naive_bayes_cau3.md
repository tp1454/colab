# Naive Bayes – Câu 3 (Multinomial văn bản – Spam vs. Not Spam)

Bài toán phân loại email với từ vựng `w1..w7`. Cho 3 email huấn luyện (E1–E3) và 1 email cần phân loại (E4). Dùng Multinomial Naive Bayes với Laplace smoothing (α=1) để tính tay prior, likelihood và dự đoán lớp cho E4.

---

## Bảng dữ liệu

| Email |  w1 |  w2 |  w3 |  w4 |  w5 |  w6 |  w7 | Label |
| :---: | --: | --: | --: | --: | --: | --: | --: | :---: |
|  E1   |   1 |   2 |   1 |   0 |   1 |   0 |   0 |   N   |
|  E2   |   0 |   2 |   0 |   0 |   1 |   1 |   1 |   N   |
|  E3   |   1 |   0 |   1 |   1 |   0 |   2 |   0 |   S   |
|  E4   |   1 |   0 |   0 |   0 |   0 |   0 |   1 |   ?   |

- Lớp: `S` (Spam), `N` (Not Spam)
- Từ vựng: V = 7 từ (`w1..w7`).

---

## (a) Tính prior và likelihood

### Priors

- Số email huấn luyện theo lớp: `N=2`, `S=1` ⇒ Tổng = 3
- \(P(N)=2/3\), \(P(S)=1/3\)

### Đếm số lần xuất hiện theo lớp (tổng token trong lớp)

Cộng E1+E2 cho lớp N, và E3 cho lớp S:

- Lớp N (E1+E2):
  - `[w1..w7] = [1, 4, 1, 0, 2, 1, 1]`, tổng token \(\Sigma_N = 10\)
- Lớp S (E3):
  - `[w1..w7] = [1, 0, 1, 1, 0, 2, 0]`, tổng token \(\Sigma_S = 5\)

### Likelihood Multinomial với Laplace smoothing (α = 1)

Công thức (cho mỗi từ \(w_i\) trong lớp \(c\)):
\[
P(w_i\mid c) = \frac{\operatorname{count}\_c(w_i) + \alpha}{\Sigma_c + \alpha V},\quad V=7,\;\alpha=1.
\]

- Mẫu số lớp N: \(\Sigma_N + V = 10 + 7 = 17\)
- Mẫu số lớp S: \(\Sigma_S + V = 5 + 7 = 12\)

Bảng xác suất (viết dưới dạng phân số và xấp xỉ):

| Word |      P(w_i      |   N)   |        ≈        | P(w_i  | S)  | ≈   |
| :--: | :-------------: | :----: | :-------------: | :----: | --- | --- |
|  w1  | (1+1)/17 = 2/17 | 0.1176 | (1+1)/12 = 2/12 | 0.1667 |
|  w2  | (4+1)/17 = 5/17 | 0.2941 | (0+1)/12 = 1/12 | 0.0833 |
|  w3  | (1+1)/17 = 2/17 | 0.1176 | (1+1)/12 = 2/12 | 0.1667 |
|  w4  | (0+1)/17 = 1/17 | 0.0588 | (1+1)/12 = 2/12 | 0.1667 |
|  w5  | (2+1)/17 = 3/17 | 0.1765 | (0+1)/12 = 1/12 | 0.0833 |
|  w6  | (1+1)/17 = 2/17 | 0.1176 | (2+1)/12 = 3/12 | 0.2500 |
|  w7  | (1+1)/17 = 2/17 | 0.1176 | (0+1)/12 = 1/12 | 0.0833 |

(Lưu ý: mỗi cột xác suất theo lớp cộng lại bằng 1.)

---

## (b) Phân lớp cho E4

E4 có vector đếm: `w1=1, w7=1`, các từ còn lại bằng 0. Với Multinomial NB:
\[
\text{Score}(c) \propto P(c) \prod\_{i=1}^{7} P(w_i\mid c)^{\text{count}\_i(E4)}.
\]
Vì các từ có đếm 0 đóng góp hệ số 1, ta chỉ cần \(w1\) và \(w7\).

- Lớp N:

  - \(P(N)=2/3\), \(P(w1\mid N)=2/17\), \(P(w7\mid N)=2/17\)
  - \(\text{Score}(N) = \tfrac{2}{3}\cdot \tfrac{2}{17}\cdot \tfrac{2}{17} = \tfrac{8}{867} \approx 0.00923\)

- Lớp S:
  - \(P(S)=1/3\), \(P(w1\mid S)=2/12\), \(P(w7\mid S)=1/12\)
  - \(\text{Score}(S) = \tfrac{1}{3}\cdot \tfrac{2}{12}\cdot \tfrac{1}{12} = \tfrac{1}{216} \approx 0.00463\)

Kết luận (MAP): \(\textbf{N}\) (Not Spam), vì \(\text{Score}(N) > \text{Score}(S)\).

---

### Ghi chú

- Smoothing là cần thiết để tránh xác suất 0 khi một từ không xuất hiện trong lớp (nó sẽ triệt tiêu toàn bộ tích).
- Multinomial NB sử dụng tần suất (đếm); biến thể Bernoulli NB dùng hiện/không hiện (0/1). Ở đây đề cho số lần xuất hiện ⇒ Multinomial là phù hợp.
