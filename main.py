from fastapi import FastAPI

# --- PHẦN PHÂN TÍCH VÀ BÁO CÁO ---
# 1. INPUT: Danh sách toàn bộ sinh viên có các trường id, name, status.
# 2. OUTPUT: Một dictionary chứa message (thông báo) và data (danh sách sinh viên lọc theo điều kiện).
# 3. ĐIỀU KIỆN LỌC: Trạng thái (status) của sinh viên phải bằng "active".
# 4. CÁC BƯỚC XỬ LÝ:
#    - Bước 1: Duyệt qua danh sách sinh viên gốc.
#    - Bước 2: Dùng vòng lặp kiểm tra từng sinh viên, nếu status == "active" thì thêm vào danh sách mới (active_students).
#    - Bước 3: Kiểm tra nếu danh sách active_students rỗng thì trả về thông báo lỗi, ngược lại trả về dữ liệu thành công.

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = []
    
    for student in students:
        if student["status"] == "active":
            active_students.append(student)
            
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }