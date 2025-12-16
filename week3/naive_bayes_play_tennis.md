# câu 1:
---
## bảng dữ liệu
| #  | Outlook  | Temp | Humidity | Windy | Play |
|:-: |:-------- |:----:|:--------:|:----: |:---:|
| 1  | Sunny    | Hot  | High     | False | No  |
| 2  | Sunny    | Hot  | High     | True  | No  |
| 3  | Overcast | Hot  | High     | False | Yes |
| 4  | Rainy    | Mild | High     | False | Yes |
| 5  | Rainy    | Cool | Normal   | False | Yes |
| 6  | Rainy    | Cool | Normal   | True  | No  |
| 7  | Overcast | Cool | Normal   | True  | Yes |
| 8  | Sunny    | Mild | High     | False | No  |
| 9  | Sunny    | Cool | Normal   | False | Yes |
|10  | Rainy    | Mild | Normal   | False | Yes |
|11  | Sunny    | Mild | Normal   | True  | Yes |
|12  | Overcast | Mild | High     | True  | Yes |
|13  | Overcast | Hot  | Normal   | False | Yes |
|14  | Rainy    | Mild | High     | True  | No  |

## (a) Prior và Likelihood cho từng thuộc tính

Ta có bộ dữ liệu gồm 14 dòng cos biến lớp Play ∈ {Yes, No} và các thuộc tính rời rạc:

- Outlook ∈ {Sunny, Overcast, Rain}
- Temp ∈ {Hot, Mild, Cool}
- Humidity ∈ {High, Normal
- Windy ∈ {True, False}

Tổng số mẫu theo lớp (**priors**):

- $P(\text{Yes}) = \frac{9}{14}$
- $P(\text{No}) = \frac{5}{14}$

Đếm theo lớp cho từng thuộc tính (frequency counts):

| Outlook  | Yes |  No |
| :------- | --: | --: |
| Sunny    |   2 |   3 |
| Overcast |   4 |   0 |
| Rain     |   3 |   2 |

| Temp | Yes |  No |
| :--- | --: | --: |
| Hot  |   2 |   2 |
| Mild |   4 |   2 |
| Cool |   3 |   1 |

| Humidity | Yes |  No |
| :------- | --: | --: |
| High     |   3 |   4 |
| Normal   |   6 |   1 |

| Windy | Yes |  No |
| :---- | --: | --: |
| True  |   3 |   3 |
| False |   6 |   2 |

Từ các đếm trên, xác suất có điều kiện (**likelihoods**) theo tần suất tương đối:

- Outlook:
  - $\left( P(\text{Sunny}|\text{Yes})=\frac{2}{9} \right), \left( P(\text{Overcast}|\text{Yes})=\frac{4}{9} \right), \left( P(\text{Rain}|\text{Yes})=\frac{3}{9} \right)$
  - $\left( P(\text{Sunny}|\text{No})=\frac{3}{5} \right), \left( P(\text{Overcast}|\text{No})=\frac{0}{5} \right), \left( P(\text{Rain}|\text{No})=\frac{2}{5} \right)$
- Temp:
  - $\left( P(\text{Hot}|\text{Yes})=\frac{2}{9} \right), \left( P(\text{Mild}|\text{Yes})=\frac{4}{9} \right), (P(\text{Cool}|\text{Yes})=\frac{3}{9})$
  - $\left( P(\text{Hot}|\text{No})=\frac{2}{5} \right), \left( P(\text{Mild}|\text{No})=\frac{2}{5} \right), (P(\text{Cool}|\text{No})=\frac{1}{5})$
- Humidity:
  - $\left( P(\text{High}|\text{Yes})=\frac{3}{9} \right), \left( P(\text{Normal}|\text{Yes})=\frac{6}{9} \right)$
  - $\left( P(\text{High}|\text{No})=\frac{4}{5} \right), \left( P(\text{Normal}|\text{No})=\frac{1}{5} \right)$
- Windy:
  - $\left( P(\text{True}|\text{Yes})=\frac{3}{9} \right), (P(\text{False}|\text{Yes})=\frac{6}{9})$
  - $\left( P(\text{True}|\text{No})=\frac{3}{5} \right), \left( P(\text{False}|\text{No})=\frac{2}{5} \right)$

Công thức Naive Bayes cho mẫu đầu vào $(x=(o,t,h,w))$:
$$
\text{score}(c\mid x) \propto P(c)\,P(o\mid c)\,P(t\mid c)\,P(h\mid c)\,P(w\mid c),\quad c\in\{\text{Yes},\text{No}\}.
$$
Dự đoán theo luật MAP (maximum a posteriori): chọn lớp có score lớn hơn; hệ số chuẩn hoá giống nhau nên không cần tính mẫu số.

---

## (b) Phân lớp với mẫu: (Sunny, Cool, High, True, ?)

Tính các điểm số chưa chuẩn hoá:

- Cho lớp Yes:
  $$
  \begin{aligned}
  \text{score}(\text{Yes}\mid x)
  &= \tfrac{9}{14}\cdot \tfrac{2}{9}\cdot \tfrac{3}{9}\cdot \tfrac{3}{9}\cdot \tfrac{3}{9} \\
  &= \tfrac{1}{189} \approx 0.00529.
  \end{aligned}
  $$

- Cho lớp No:
  $$
  \begin{aligned}
  \text{score}(\text{No}\mid x)
  &= \tfrac{5}{14}\cdot \tfrac{3}{5}\cdot \tfrac{1}{5}\cdot \tfrac{4}{5}\cdot \tfrac{3}{5} \\
  &= \tfrac{18}{875} \approx 0.02057.
  \end{aligned}
  $$

Kết luận: **NO** vì (0.02057 > 0.00529).

---

## (c) Phân lớp khi dữ liệu bị thiếu 

Với $(x'=(?,\;\text{Cool},\;\text{High},\;\text{True}))$, ta bỏ thừa số của thuộc tính thiếu (tương đương marginalize vì tổng theo một thuộc tính bằng 1):
$$
\text{score}(c\mid x') \propto P(c)\,P(\text{Cool}\mid c)\,P(\text{High}\mid c)\,P(\text{True}\mid c).
$$

- Cho lớp Yes:
  $$
  \tfrac{9}{14}\cdot \tfrac{3}{9}\cdot \tfrac{3}{9}\cdot \tfrac{3}{9}
  = \tfrac{1}{42} \approx 0.02381.
  $$

- Cho lớp No:
  $$
  \tfrac{5}{14}\cdot \tfrac{1}{5}\cdot \tfrac{4}{5}\cdot \tfrac{3}{5}
  = \tfrac{6}{175} \approx 0.03429.
$$

Kết luận: **NO** vì (0.03429 > 0.02381).

---

# Câu 2:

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
- $(P(\text{Yes}) = 9/14 \approx 0.6429)$
- $(P(\text{No}) = 5/14 \approx 0.3571)$

### Thuộc tính rời rạc (đếm theo lớp → xác suất)

| Outlook  | Yes |  No | $P(\cdot\mid\text{Yes})$ | $P(\cdot\mid\text{No})$ |
| :------- | --: | --: | -----------------------: | ----------------------: |
| sunny    |   2 |   3 |                      2/9 |                     3/5 |
| overcast |   4 |   0 |                      4/9 |                     0/5 |
| rain     |   3 |   2 |                      3/9 |                     2/5 |

| Windy | Yes |  No | $P(\cdot\mid\text{Yes})$ | $P(\cdot\mid\text{No})$ |
| :---- | --: | --: | -----------------------: | ----------------------: |
| true  |   3 |   3 |                      3/9 |                     3/5 |
| false |   6 |   2 |                      6/9 |                     2/5 |

### Thuộc tính liên tục (Gaussian theo lớp, ML estimates)

Dùng ước lượng ML (chia cho ($N_c$), không phải ($N_{c-1}$)). Với mỗi lớp (c):

- Trung bình: $(\mu*{j,c} = \frac{1}{N_c}\sum x*{j})$
- Phương sai: $(\sigma^2*{j,c} = \frac{1}{N_c}\sum (x_j - \mu*{j,c})^2)$
- Mật độ Gaussian: $(\mathcal{N}(x;\mu,\sigma^2) = \frac{1}{\sqrt{2\pi\sigma^2}}\exp\!\Big(-\frac{(x-\mu)^2}{2\sigma^2}\Big))$

Tham số (làm tròn 3 chữ số thập phân):

- Lớp Yes $(N\_{\text{Yes}}=9)$:
  - Temperature: $(\mu=73.000), (\sigma^2=33.778)$
  - Humidity: $(\mu=78.222), (\sigma^2=86.840)$
- Lớp No $(N\_{\text{No}}=5)$:
  - Temperature: $(\mu=74.600), (\sigma^2=49.840)$
  - Humidity: $(\mu=84.000), (\sigma^2=74.000)$

---

## (b) Phân lớp mẫu: (Outlook = sunny, Temperature = 66, Humidity = 90, Windy = true)

Naive Bayes:

$$
S_c \propto P(c)\,P(\text{Outlook}=\text{sunny}\mid c)\,P(\text{Windy}=\text{true}\mid c)\,\mathcal{N}(66;\mu_{T,c},\sigma^2_{T,c})\,\mathcal{N}(90;\mu_{H,c},\sigma^2_{H,c}).
$$

- Hệ số rời rạc × prior:

  - Yes: $((9/14)\cdot(2/9)\cdot(3/9)=1/21\approx 0.047619)$
  - No: $((5/14)\cdot(3/5)\cdot(3/5)=9/70\approx 0.128571)$

- Hệ số Gaussian:

  - Yes: $(\mathcal{N}(66;73.000,33.778)\approx 0.03326), (\mathcal{N}(90;78.222,86.840)\approx 0.01927)$
  - No: $(\mathcal{N}(66;74.600,49.840)\approx 0.02695), (\mathcal{N}(90;84.000,74.000)\approx 0.03637)$

- Tích điểm số:
  - Yes: $(S\_{\text{Yes}} \approx (1/21)\cdot 0.03326\cdot 0.01927 \approx 3.05\times10^{-5})$
  - No: $(S\_{\text{No}} \approx (9/70)\cdot 0.02695\cdot 0.03637 \approx 1.27\times10^{-4})$

Kết luận: $(\textbf{No}), vì (S*{\text{No}} > S*{\text{Yes}})$.

---

# Câu 3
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


- Số email huấn luyện theo lớp: N=2, S=1 ⇒ Tổng = 3
- $(P(N)=2/3), (P(S)=1/3)$


Cộng E1+E2 cho lớp N, và E3 cho lớp S:

- Lớp N (E1+E2):
  - [w1..w7] = [1, 4, 1, 0, 2, 1, 1], tổng token $(\Sigma_N = 10)$
- Lớp S (E3):
  - [w1..w7] = [1, 0, 1, 1, 0, 2, 0], tổng token $(\Sigma_S = 5)$

### Likelihood

Công thức (cho mỗi từ (w_i) trong lớp (c)):
$$
P(w_i\mid c) = \frac{\operatorname{count}\_c(w_i) + \alpha}{\Sigma_c + \alpha V},\quad V=7,\;\alpha=1.
$$

- Mẫu số lớp N: $(\Sigma_N + V = 10 + 7 = 17)$
- Mẫu số lớp S: $(\Sigma_S + V = 5 + 7 = 12)$

Bảng xác suất:

| Word |   $P(w_{iN})$   |   ≈    |   $P(w_{iS}$    |   ≈    |
| :--: | :-------------: | :----: | :-------------: | :----: |
|  w1  | (1+1)/17 = 2/17 | 0.1176 | (1+1)/12 = 2/12 | 0.1667 |
|  w2  | (4+1)/17 = 5/17 | 0.2941 | (0+1)/12 = 1/12 | 0.0833 |
|  w3  | (1+1)/17 = 2/17 | 0.1176 | (1+1)/12 = 2/12 | 0.1667 |
|  w4  | (0+1)/17 = 1/17 | 0.0588 | (1+1)/12 = 2/12 | 0.1667 |
|  w5  | (2+1)/17 = 3/17 | 0.1765 | (0+1)/12 = 1/12 | 0.0833 |
|  w6  | (1+1)/17 = 2/17 | 0.1176 | (2+1)/12 = 3/12 | 0.2500 |
|  w7  | (1+1)/17 = 2/17 | 0.1176 | (0+1)/12 = 1/12 | 0.0833 |


---

## (b) Phân lớp cho E4

E4 có vector đếm: `w1=1, w7=1`, các từ còn lại bằng 0. Với Multinomial NB:
$$
\text{Score}(c) \propto P(c) \prod\_{i=1}^{7} P(w_i\mid c)^{\text{count}\_i(E4)}.
$$
Vì các từ có đếm 0 đóng góp hệ số 1, ta chỉ cần (w1) và (w7).

- Lớp N:

  - $(P(N)=2/3), (P(w1\mid N)=2/17), (P(w7\mid N)=2/17)$
  - $(\text{Score}(N) = \tfrac{2}{3}\cdot \tfrac{2}{17}\cdot \tfrac{2}{17} = \tfrac{8}{867} \approx 0.00923)$

- Lớp S:
  - $(P(S)=1/3), (P(w1\mid S)=2/12), (P(w7\mid S)=1/12)$
  - $(\text{Score}(S) = \tfrac{1}{3}\cdot \tfrac{2}{12}\cdot \tfrac{1}{12} = \tfrac{1}{216} \approx 0.00463)$

Kết luận: N vì $\text{Score}(N) > \text{Score}(S)$.

---
