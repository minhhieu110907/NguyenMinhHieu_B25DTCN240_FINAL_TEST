from rich.table import Table
from rich.console import Console

console = Console()


class Patient:
    def __init__(self,id,name,age,disease_name,examination_fee,medicine_fee,test_fee,insurance_discount):
        self.id = id
        self.name = name
        self.age = age
        self.disease_name = disease_name
        self.examination_fee = examination_fee
        self.medicine_fee = medicine_fee
        self.test_fee = test_fee
        self.insurance_discount = insurance_discount


        self.total_hospital_fee = 0
        self.fee_type = ""

        self.calculate_hospital_fee()
        self.classify_fee()

    def calculate_hospital_fee(self):
        self.total_hospital_fee = self.examination_fee + self.medicine_fee + self.test_fee - self.insurance_discount

    def classify_fee(self):
        if self.total_hospital_fee < 500_000:
            self.fee_type = "Thấp"

        elif self.total_hospital_fee < 2_000_000:
            self.fee_type = "Trung bình"

        elif self.total_hospital_fee < 5_000_000:
            self.fee_type = "Cao"

        else:
            self.fee_type = "Rất cao"



class PatientManager:
    def __init__(self):
        self.patients = [
            Patient("P01", "Nguyen Van A", 18, "Viem Phoi", 1000000, 100000, 500000, 200000),
            Patient("P02", "Nguyen Van B", 38, "Viem Hong", 2000000, 1000000, 5000000, 3000000),
            Patient("P03", "Nguyen Van C", 58, "Viem Xoang", 9000000, 1000000, 5000000, 4000000)
        ]

    def print_table(self,patients,title):
        table = Table(title=title)

        columns = ["Mã bệnh nhân", "Tên bệnh nhân", "Tuổi", "Tên bệnh", "Phí khám", "Phí thuốc", "Phí xét nghiệm", "Số tiền bảo hiểm hỗ trợ", "Tổng viện phí", "Phân loại viện phí"]

        for col in columns:
            table.add_column(col)


        for patient in patients:
            table.add_row(
                patient.id,
                patient.name,
                str(patient.age),
                patient.disease_name,
                str(patient.examination_fee),
                str(patient.medicine_fee),
                str(patient.test_fee),
                str(patient.insurance_discount),
                str(patient.total_hospital_fee),
                patient.fee_type
            )

        console.print(table)

    def show_all(self):
        if len(self.patients) == 0:
            console.print("[yellow]Danh sách bệnh nhân đang rỗng![/yellow]")
            return
        self.print_table(self.patients,"DANH SÁCH BỆNH NHÂN")


    def find_patient_by_id(self,id):
        return next((patient for patient in self.patients if patient.id == id), None)
    
    def input_id(self):
        while True:
            id = input("Nhập vào mã bệnh nhân: ").strip().upper()

            if not id:
                console.print("[red]Mã bệnh nhân không được để trống![/red]")
                continue

            return id
        
    def get_new_by_id(self):
        while True:
            id = self.input_id()

            patient = self.find_patient_by_id(id)
            if patient:
                console.print("[red]Mã bệnh nhân đã trùng[/red]")
                continue

            return id
        
    def get_existing_patient(self):
        id = self.input_id()

        return self.find_patient_by_id(id)
    
    def input_alpha(self, label):
        while True:
            name = input(f"Nhập vào tên {label}: ").strip().title()

            if not name:
                console.print(f"[red]Tên {label} không được rỗng![/red]")
                continue

            if name.isdigit():
                console.print(f"[red]Tên {label} không được là số![/red]")
                continue

            return name
        

    def input_number(self,label):
        while True:
            try:
                value = int(input(f"Nhập {label}: "))

                if value < 0:
                    console.print(f"[red]Vui lòng nhập {label} lớn hơn hoặc bằng 0![/red]")
                    continue

                return value
            except ValueError:
                console.print(f"[red]Vui lòng nhập {label} là số![/red]")
    
    def age_process(self):
        while True:
            age = self.input_number("tuổi")

            if age > 120:
                console.print(f"[red]Vui lòng nhập tuổi nhỏ hơn hoặc bằng 120![/red]")
                continue
        
            return age
        
    
    def add_patient(self):
        id = self.get_new_by_id()
        name = self.input_alpha("bệnh nhân")
        age = self.age_process()
        disease_name = self.input_alpha("bệnh")
        examination_fee = self.input_number("phí khám")
        medicine_fee = self.input_number("phí thuốc")
        test_fee  = self.input_number("phí xét nghiệm")
        insurance_discount  = self.input_number("phí bảo hiểm hỗ trợ")

        self.patients.append(Patient(id,name,age,disease_name,examination_fee,medicine_fee,test_fee,insurance_discount))
        console.print(f"[green]Thêm bệnh nhân thành công![/green]")        

    def update_patient(self):
        patient = self.get_existing_patient()

        if not patient:
            console.print(f"[red]Không tìm thấy bệnh nhân cần cập nhật![/red]")
            return

        patient.examination_fee = self.input_number("phí khám")
        patient.medicine_fee = self.input_number("phí thuốc")
        patient.test_fee  = self.input_number("phí xét nghiệm")
        patient.insurance_discount  = self.input_number("phí bảo hiểm hỗ trợ")

        patient.calculate_hospital_fee()
        patient.classify_fee()

        console.print(f"[green]Cập nhật bệnh nhân thành công![/green]")   
        
         

    def delete_patient(self):
        patient = self.get_existing_patient()

        if not patient:
            console.print(f"[red]Không tìm thấy bệnh nhân cần xoá![/red]")
            return


        while True:
            choose = input("Bạn có chắc muốn xóa bệnh nhân này không? (Y/N): ").strip().lower()

            if choose == "y":
                self.patients.remove(patient)
                console.print(f"[green]Xoá bệnh nhân thành công![/green]") 
                return
            
            elif choose == "n":
                console.print(f"[yellow]Đã huỷ thao tác xoá![/yellow]") 
                return
            else:
                console.print(f"[red]Chỉ chọn (Y/N)![/red]") 

    def search_patient(self):
        while True:
            keyword = input("Nhập từ khoá bạn muốn tìm kiếm: ").strip().lower()

            if not keyword:
                console.print("[red]Từ khoá không được rỗng![/red]")
                continue
            break

        result = [patient for patient in self.patients if keyword in patient.name.lower() or keyword in patient.disease_name.lower()]

        if len(result) == 0:
            console.print(f"[red]Không tìm thấy chủ hộ phù hợp![/red]") 
            return
        
        self.print_table(result,"KẾT QUẢ TÌM KIẾM")

    def exit_app(self):
        console.print("[green]Cảm ơn bạn đã sử dụng hệ thống quản lý bệnh nhân![/green]")
        exit()


    @staticmethod
    def menu():
        print(f"""
================ MENU ================
1. Hiển thị danh sách bệnh nhân
2. Thêm bệnh nhân mới
3. Cập nhật viện phí bệnh nhân
4. Xóa bệnh nhân
5. Tìm kiếm bệnh nhân
6. Thoát
=====================================
""")

    def run(self):
        action = {
            1: self.show_all,
            2: self.add_patient,
            3: self.update_patient,
            4: self.delete_patient,
            5: self.search_patient,
            6: self.exit_app
        }

        while True:
            self.menu()

            try:
                choice = int(input("Nhập lựa chọn của bạn: "))

                action[choice]()
            except (ValueError,KeyError):
                console.print("[red]Vui lòng nhập số từ 1-6![/red]")

if __name__ == "__main__":
    manager = PatientManager()
    manager.run()
            

        

        