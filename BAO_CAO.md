# Lab 6: Kho khoá-giá trị theo quorum (luật bỏ phiếu Gifford)

## Đề
Cài đặt và kiểm chứng NR + NW > N, NW > N/2 trên các cấu hình đọc/ghi mô phỏng.

## Chạy
`python main.py` (không cần thư viện ngoài)

## Thiết kế
N = 7 replica trong bộ nhớ. Ghi: lấy version lớn nhất trong write quorum, tăng 1, ghi vào quorum đó.
Đọc: trả bản có version lớn nhất trong read quorum. Quorum chọn ngẫu nhiên trong các node còn sống.

## Vì sao cần hai điều kiện
- NR + NW > N: read quorum luôn chứa ít nhất một node của lần ghi gần nhất.
- NW > N/2: hai lần ghi có node chung, nên version không bị cấp trùng.

## Đánh đổi
| Cấu hình | NR / NW | Đọc chịu chết | Ghi chịu chết |
|---|---|---|---|
| Đọc nhiều | 1 / 7 | 6 | 0 |
| Cân bằng | 3 / 5 | 4 | 2 |
| Ghi nhiều | 4 / 4 | 3 | 3 |

## Giới hạn
Mô phỏng một tiến trình, không có mạng và không xử lý ghi đồng thời bằng khoá.
