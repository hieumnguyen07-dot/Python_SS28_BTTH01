import re
from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_id, name):
        if not re.match(r"^RKE\d{7}$", emp_id):
            raise ValueError("Mã nhân sự không hợp lệ! Phải gồm 10 ký tự và bắt đầu bằng RKE.")
        self.emp_id = emp_id
        self._name = name
        self.__working_hours = 0

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value.strip().upper()

    @property
    def working_hours(self):
        return self.__working_hours

    @working_hours.setter
    def working_hours(self, value):
        if value < 0:
            raise ValueError("Số giờ làm việc không được âm.")
        self.__working_hours = value

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if isinstance(other, BaseEmployee):
            return self.working_hours + other.working_hours
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, BaseEmployee):
            return self.working_hours < other.working_hours
        return NotImplemented

    @staticmethod
    def validate_employee_code(emp_code):
        return bool(re.match(r"^RKE\d{7}$", emp_code))

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate
        print(f"Mức lương cơ sở toàn công ty đã cập nhật thành: {new_rate}")

class Lecturer(BaseEmployee):
    def __init__(self, emp_id, name):
        super().__init__(emp_id, name)
        self.teaching_slots = 0

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        self.teaching_slots += progress

    def conduct_class(self):
        self.teaching_slots += 1
        self.working_hours += 2

class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_id, name):
        super().__init__(emp_id, name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        self.revenue_generated += progress

class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_id, name):
        Lecturer.__init__(self, emp_id, name)
        AdmissionStaff.__init__(self, emp_id, name)

    def calculate_salary(self):
        salary = (self.working_hours * self.base_salary_rate) + \
                 (self.teaching_slots * 500000) + \
                 (self.revenue_generated * 0.05)
        return salary

    def update_kpi(self, progress):
        pass 

class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Ngân hàng đối tác đã giải ngân thành công {amount:,.0f} VND tới nhân sự {employee.emp_id}.")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"[Hệ thống TCB Corporate]: Đang xử lý lệnh chuyển tiền...")
        print(f"Ngân hàng đối tác đã giải ngân thành công {amount:,.0f} VND tới nhân sự {employee.emp_id}.")

def execute_payroll(payment_service, employee, amount):
    if hasattr(payment_service, 'transfer_salary'):
        payment_service.transfer_salary(employee, amount)
    else:
        raise AttributeError("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ!")

employees = []
current_employee = None

def main():
    global current_employee
    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI")
        print("4. Tổng hợp quỹ lương")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất")
        print("6. Giải ngân lương qua Cổng thanh toán")
        print("7. Thoát")
        
        choice = input("Chọn chức năng (1-7): ")
        
        try:
            if choice == '1':
                print("1. Lecturer | 2. Admission Staff | 3. Hybrid Manager")
                type_ch = input("Chọn: ")
                eid = input("Nhập mã (RKE1234567): ")
                name = input("Nhập tên: ")
                
                if type_ch == '1': emp = Lecturer(eid, name)
                elif type_ch == '2': emp = AdmissionStaff(eid, name)
                elif type_ch == '3': emp = HybridManager(eid, name)
                
                employees.append(emp)
                current_employee = emp
                print("Tuyển dụng thành công!")

            elif choice == '2':
                if not current_employee: raise Exception("Chưa chọn nhân sự!")
                print(f"Loại: {type(current_employee).__name__}")
                print(f"MRO: {[c.__name__ for c in type(current_employee).mro()]}")
                
            elif choice == '3':
                if not current_employee: raise Exception("Chưa chọn nhân sự!")
                print("1. Thêm ca dạy | 2. Thêm doanh số")
                sub = input("Chọn: ")
                val = float(input("Nhập giá trị: "))
                if val <= 0: raise ValueError("Số liệu không được <= 0")
                
                if sub == '1' and hasattr(current_employee, 'conduct_class'):
                    current_employee.conduct_class()
                elif sub == '2':
                    current_employee.update_kpi(val)
                print("Cập nhật thành công!")

            elif choice == '4':
                print(f"Lương: {current_employee.calculate_salary():,.0f} VND")

            elif choice == '5':
                other = employees[0] if employees[0] != current_employee else employees[-1]
                print(f"Tổng giờ: {current_employee + other}")
                print(f"A < B: {current_employee < other}")

            elif choice == '6':
                service = VietcombankCorporateService() if input("1.VCB 2.TCB: ") == '1' else TechcombankCorporateService()
                execute_payroll(service, current_employee, current_employee.calculate_salary())

            elif choice == '7': break
            
        except Exception as e:
            print(f"Lỗi: {e}")

if __name__ == "__main__":
    main()