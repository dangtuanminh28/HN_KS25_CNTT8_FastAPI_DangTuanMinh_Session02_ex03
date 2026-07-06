'''
Phân tích
1. Input: Danh sách sinh viên (students), danh sách tồn tại (status)
2. Output: thông báo message :
            Nếu sinh viên có hoạt động "status": "active"  -> In danh sách
            Nếu không trả về thông báo rỗng (message) và "data": [] (rỗng)
3. Điều kiện xác định sinh viên đang học: status == "active"
4. Các bước:
    4.1 Nhập request của Client gửi đến url /students/active
    4.2 Vòng lặp for để lọc nhưng sinh viên status == "active" có hoạt động không
    4.3 Kiểm tra danh sách tồn tại không
        Nếu có in tất cả sinh viên có active
        Nếu không báo không tồn tại
'''

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_list = []
    
    for student in students:
        if student["status"] == "active":
            active_list.append(student)
            
    if not active_list:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    else:
        return active_list