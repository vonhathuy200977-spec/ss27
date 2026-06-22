def check_space(prompt):
    while True:
        value = input(prompt)
        if len(value.strip()) == 0:
            print ("Dữ liệu đầu vào không được để trống!")
        else:
            return value

def check_num_in_str(prompt):
    while True:
        value = check_space(prompt)
        has_Num = True
        for char in value:
            if char.isdigit() == True:
                has_Num = False
                break
        if has_Num == False:
            print ("Tên không được chứa số!")
        else:
            return value

def change_into_float(prompt):
    while True:
        try:
            value = float(check_space(prompt))
            if value >= 0.0 and value <= 10.0:
                return value
            else:
                print ("Dữ liệu đầu chỉ được nhập từ 0 đến 10!")
        except ValueError:
            print ("Dữ liệu đầu vào phải là số!")

class Student:
    def __init__(self, id, name, theory_score, practice_score, project_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.project_score = project_score
        self.final_score = 0
        self.academic_rank = ""
    
    def calculate_final_score(self):
        self.final_score = (self.theory_score * 0.2) + (self.practice_score * 0.3) + (self.project_score * 0.5)
        return self.final_score

    def classify_academic_rank(self):
        if self.final_score < 5.0:
            self.academic_rank = "Yếu"
        elif self.final_score >= 5.0 and self.final_score < 7.0:
            self.academic_rank = "Trung bình"
        elif self.final_score >= 7.0 and self.final_score < 8.0:
            self.academic_rank = "Khá"
        else:
            self.academic_rank = "Giỏi"


class StudentManager:
    def __init__(self):
        self.students : list[Student] = []
    
    # THÊM SINH VIÊN
    def add_std (self):
        print()
        print ("==== THÊM SINH VIÊN MỚI ====")
        list_id = [std.id for std in self.students] 
        while True:
            std_id = check_space("Nhập ID học sinh mới: ").strip()
            if std_id.upper() in list_id:
                print ("ID đã tồn tại!")
            else:
                break
        std_full_name = check_num_in_str("Nhập tên học sinh mới: ").strip()
        std_theory_sc = change_into_float("Nhập điểm lý thuyết: ")
        std_practice_sc = change_into_float("Nhập điểm thực hành: ")
        std_project_sc = change_into_float("Nhập điểm đồ án: ")

        new_std = Student(std_id.upper(), std_full_name.strip().title(), std_theory_sc, std_practice_sc, std_project_sc)
        new_std.calculate_final_score()
        new_std.classify_academic_rank()
        self.students.append(new_std)
        print ("Thêm sinh viên thành công!")
    
    # HIỂN THỊ SINH VIÊN
    def show_std(self):
        if len(self.students) == 0:
            print ("Hiện chưa có sinh viên trong danh sách!")
        else:
            print()
            print ("==== DANH SÁCH SINH VIÊN ====")
            print (f"{"Mã SV":<6} | {"Họ tên":<15} | {"Điểm Lý Thuyết":<5} | {"Điểm Thực Hành":<7} | {"Điểm Đồ Án":<7} | {"Điểm Tổng Kết":<7} | {"Học Lực":<10}")
            for std in self.students:
                print (f"{std.id:<6} | {std.name:<15} | {std.theory_score:<14} | {std.practice_score:<14} | {std.project_score:<10} | {std.final_score:<13} | {std.academic_rank:<10}")
    
    # CẬP NHẬT SINH VIÊN
    def update_score(self):
        if len(self.students) == 0:
            print ("Hiện chưa có sinh viên trong danh sách!")
        else:
            print()
            print ("==== CẬP NHẬT ĐIỂM THEO ID ====")
            id_update = check_space("Nhập ID sinh viên để cập nhật: ")
            found = False
            for std in self.students:
                if id_update.strip().upper() == std.id:
                    found = True
                    std.theory_score = change_into_float("Nhập điểm lý thuyết mới: ")
                    std.practice_score = change_into_float("Nhập điểm thực hành mới: ")
                    std.project_score = change_into_float("Nhập điểm đồ án mới: ")
                    std.calculate_final_score()
                    std.classify_academic_rank()
                    print ("Cập nhật thành công!")
                    break
            if found == False:
                print ("Mã sinh viên không tồn tại trong danh sách!")

    # XÓA SINH VIÊN
    def delete_std(self):
        if len(self.students) == 0:
            print ("Hiện chưa có sinh viên trong danh sách!")
        else:
            print()
            print ("==== XÓA SINH VIÊN THEO ID ====")
            id_delete = check_space("Nhập ID sinh viên để xóa: ")
            found = False
            for std in self.students:
                if id_delete.strip().upper() == std.id:
                    found = True
                    del_choice = check_space("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip().upper()
                    match del_choice:
                        case "Y":
                            self.students.remove(std)
                            print ("Xóa sinh viên thành công!")
                        case "N":
                            print ("Hủy thao tác xóa sinh viên!")
                        case _:
                            print ("Lựa chọn không hợp lệ!")
                    break
            if found == False:
                print ("Mã sinh viên không tồn tại trong danh sách!")
    
    # TÌM SINH VIÊN
    def search_std(self):
        if len(self.students) == 0:
            print ("Hiện chưa có sinh viên trong danh sách!")
        else:
            print()
            print ("==== TÌM SINH VIÊN THEO TÊN ====")
            name_find = check_space("Nhập tên sinh viên để tìm: ")
            found = False
            for std in self.students:
                if name_find.strip().lower() in std.name.lower():
                    found = True
                    print (f"{std.id:<6} | {std.name:<15} | {std.theory_score:<14} | {std.practice_score:<14} | {std.project_score:<10} | {std.final_score:<13} | {std.academic_rank:<10}")
            if found == False:
                print ("Không tìm thấy sinh viên phù hợp!")


def main ():
    student_manager = StudentManager()
    while True:
        print (""" 
================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật thông tin sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên theo tên
6. Thoát
=====================================""")
        choice = input ("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                student_manager.add_std()
            case "2":
                student_manager.show_std()
            case "3":
                student_manager.update_score()
            case "4":
                student_manager.delete_std()
            case "5":
                student_manager.search_std()
            case "6":
                print ("Thoát chương trình!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()  