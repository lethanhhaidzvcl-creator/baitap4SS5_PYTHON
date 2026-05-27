print("=== HỆ THỐNG KIỂM TRA ĐIỂM DANH ===")

total_branches = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, total_branches + 1):

    print(f"\n===== CHI NHÁNH {branch} =====")

    for classroom in range(1, 3):

        while True:

            students = int(
                input(f"Nhập số học viên đi học của lớp {classroom}: ")
            )

            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            break

        if students == 0:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            )
            continue

        if students >= 20:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp học ổn định"
            )

        else:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp cần được nhắc nhở theo dõi"
            )
# Nhập total_branches

# Lặp từng chi nhánh:
#     Lặp 2 lớp học:

#         Nhập students

#         Nếu students < 0:
#             báo lỗi
#             nhập lại

#         Nếu students == 0:
#             báo lớp vắng
#             bỏ qua đánh giá

#         Nếu students >= 20:
#             lớp ổn định

#         Ngược lại:
#             lớp cần nhắc nhở