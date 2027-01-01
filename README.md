# Bài tập 06: Quorum-Based Key-Value Store (Voting Rules)

## A. Thông tin chung
- **Trường:** Học viện Công nghệ Bưu chính Viễn thông - Phân viện Thành phố Hồ Chí Minh
- **Khoa:** Công nghệ Thông tin 2
- **Môn học phần:** INT1405 - Hệ thống Phân tán
- **Mã sinh viên:** N23DCCN097
- **Họ và tên:** Dương Quốc Khánh
- **Email trường:** n23dccn097@student.ptithcm.edu.vn

## B. Mô tả bài tập
Bài tập cuối **bài giảng 6** (nhóm bài tính điểm chuyên cần).

**Ngôn ngữ / công nghệ yêu cầu:** Python, Java, or Go

**Yêu cầu:** Implement and validate Gifford's quorum inequalities (NR + NW > N and NW > N/2) across simulated read/write configs.

**Sản phẩm cần nộp:** Quorum validator script, read-heavy vs. balanced test cases, console trace.

**Tiêu chí chấm:**

- Gifford Quorum Inequality Validation (45%): Correct enforcement of NR + NW > N and NW > N/2 overlap rules.
- Read/Write Configuration Tests (35%): Demonstrates read-heavy, write-heavy, and crash-tolerance scenarios.
- Documentation & Trace Output (20%): Clear console output and concise explanation of quorum trade-offs.

Thiết kế và giải thích chi tiết: [BAO_CAO.md](BAO_CAO.md)

## Cài đặt và chạy
Cần Python 3.10 trở lên. Không cần cài thư viện ngoài.

```bash
python main.py
```

Dữ liệu mẫu được tạo sẵn trong mã. Kết quả mẫu: [output.log](output.log).

## Ảnh chụp màn hình
![Kết quả chạy chương trình](images/ket-qua.png)
![Kết quả chạy chương trình](images/ket-qua2.png)
![Kết quả chạy chương trình](images/ket-qua3.png)
