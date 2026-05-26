# ================================================
# KIỐK HR TỰ PHỤC VỤ - Cập nhật Hồ sơ & Đánh giá KPI
# TechCorp - Chuyển đổi số quy trình HR
# ================================================

def get_valid_input(prompt, validation_func, error_msg, input_type=str):
    """Hàm hỗ trợ nhập dữ liệu có validation (Foolproof UX)"""
    while True:
        try:
            user_input = input(prompt).strip()
            value = input_type(user_input)
            if validation_func(value):
                return value
            else:
                print(f"❌ {error_msg}")
        except ValueError:
            print(f"❌ Dữ liệu không hợp lệ! Vui lòng nhập đúng định dạng.")


def print_employee_profile(employee):
    """In Hồ sơ Nhân sự Điện tử"""
    print("\n" + "="*60)
    print(" " * 20 + "E-PROFILE CẬP NHẬT")
    print("="*60)
    print(f" - ID          : {employee['employee_id']}")
    print(f" - Name        : {employee['employee_name']}")
    print(f" - Salary      : {employee['current_salary']:,.0f} VND")
    print(f" - KPI Score   : {employee['performance_score']:.1f} / 5.0")
    print(f" - Experience  : {employee['experience_years']} years")
    print("="*60)


def print_system_log(employee):
    """In IT System Log"""
    print("\n" + "-"*50)
    print("IT SYSTEM LOG")
    print("-"*50)
    print(f"employee_id        | <class '{type(employee['employee_id']).__name__}'>")
    print(f"employee_name      | <class '{type(employee['employee_name']).__name__}'>")
    print(f"current_salary     | <class '{type(employee['current_salary']).__name__}'>")
    print(f"performance_score  | <class '{type(employee['performance_score']).__name__}'>")
    print(f"experience_years   | <class '{type(employee['experience_years']).__name__}'>")
    print("-"*50)


# ====================== MAIN PROGRAM ======================

print("🔷 KIỐK HR - CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI 🔷\n")

while True:
    print("\n" + "─"*70)
    print("NHẬP THÔNG TIN NHÂN VIÊN MỚI")
    print("─"*70)

    # 1. Employee ID
    employee_id = get_valid_input(
        "1. Enter Employee ID: ",
        lambda x: len(x) > 0,
        "Employee ID không được để trống!",
        str
    )

    # 2. Full Name
    employee_name = get_valid_input(
        "2. Enter Full Name: ",
        lambda x: len(x) > 0,
        "Tên không được để trống!",
        str
    )

    # 3. Current Salary
    current_salary = get_valid_input(
        "3. Enter current Salary in VND (Number > 0): ",
        lambda x: x > 0,
        "Lương phải lớn hơn 0! Vui lòng nhập lại.",
        float
    )

    # 4. Performance Score (KPI)
    performance_score = get_valid_input(
        "4. Enter Performance Score (1.0 to 5.0): ",
        lambda x: 1.0 <= x <= 5.0,
        "Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!",
        float
    )

    # 5. Years of Experience
    experience_years = get_valid_input(
        "5. Enter Year of Experience (Integer ≥ 0): ",
        lambda x: x >= 0,
        "Số năm kinh nghiệm không được âm!",
        int
    )

    # Lưu thông tin nhân viên
    employee = {
        "employee_id": employee_id,
        "employee_name": employee_name,
        "current_salary": current_salary,
        "performance_score": performance_score,
        "experience_years": experience_years
    }

    # In kết quả
    print_employee_profile(employee)
    print_system_log(employee)

    # Hỏi tiếp tục
    while True:
        continue_choice = input("\nBạn có muốn nhập nhân viên khác không? (y/n): ").strip().lower()
        if continue_choice in ['y', 'n']:
            break
        print("Vui lòng chỉ nhập 'y' hoặc 'n'.")

    if continue_choice == 'n':
        print("\n👋 Đang tắt Kiosk... Tạm biệt!")
        break