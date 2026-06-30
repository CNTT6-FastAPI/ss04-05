from fastapi import FastAPI, status, HTTPException
# Kiểm soát và xử lý dữ liệu đầu vào của người dùng
from pydantic import BaseModel, Field

app = FastAPI(
    title = "Manager Students",
    description = "Đây là API quản lý sinh viên Rikkei",
    version = "1.0.1"
)
# Định nghĩa dữ liệu người dùng
class StudentSchema(BaseModel):
    username: str = Field(..., min_length=8, max_length=20)
    password: str
    # Greater than -> Lớn hơn, Less than -> nhỏ hơn, 
    # Greater than or Equal -> Lơn hơn hoặc bằng
    # Less than or Equal -> Lơn hơn hoặc bằng
    age: int = Field(...,ge=18, le=100, description="Tuổi phải lớn hơn 18 và bé hơn 100" )
    status: bool = True

# Tạo Mock Data ( Dữ liệu mẫu )
student_dtb = [
    {"id": 1, "username": "minhnghia", "password": "123", "age": 18},
    {"id": 2, "username": "nhathuy", "password": "456", "age": 35, "status": False},
    {"id": 3, "username": "tuyetnhung", "password": "abc123", "age": 18},
    {"id": 4, "username": "minhduc", "password": "cde321", "age": 28},
]

# Tạo API để lấy danh sách sinh viên
# decorator
@app.get("/students", tags=["Students"])
def get_all_students():
    return {
        # Mã trạng thái: 200 - 300 tương đương xử lý thành công
        "status_code": 200,
        "message": "Lấy danh sách thành công",
        "data": student_dtb
    }

# Tạo API để thêm sinh viên
@app.post("/students", tags=["Students"], status_code=status.HTTP_201_CREATED)
def add_students(student: StudentSchema):
    student_id = len(student_dtb) + 1
    new_student = {
        "id": student_id,
        "username": student.username,
        "password": student.password
    }
    student_dtb.append(new_student)
    return {
        "status_code": 201,
        "message": "Thêm sinh viên thành công",
        "data": new_student
    }

# Tạo API để lấy 1 sinh viên cụ thể
# Path parameter
@app.get("/students/{student_id}", tags=["Students"])
def get_student(student_id: int):
    for student in student_dtb:
        if student_id == student.get("id"):
            return {
                "status_code": 200,
                "message": "Lấy sinh viên thành công",
                "data": student
            }
    return {
        "message": "Không tìm thấy"
    }
# Lấy danh sách sinh viên nhưng lọc theo điều kiện
# Query parameter

@app.get("/student/condition", tags=["Students"], summary="Lấy ds sinh viên theo điều kiện", status_code=status.HTTP_200_OK)
def get_students(
    keyword: str,
    limit: int,
    # status: bool
):
    list_student = []
    for student in student_dtb:
        if keyword.lower() in student.get("username"):
            list_student.append(student)

    if not list_student:
        return {
            "message": "Không tim thấy"
        }
    result = list_student[:limit]

    return {
        "status_code": 200,
        "message": "Lấy danh sách thành công",
        "data": result
    }

# Tạo API để xóa 1 sinh viên theo ID
@app.delete("/students/{student_id}", tags=["Students"], status_code= 200)
def del_student(del_id : int):
    # for student in student_dtb:
    #     if student.get("id") == del_id:
    #         student_dtb.remove(student)
    student_find = next((std for std in student_dtb if std.get("id") == del_id), None)
    if student_find is None:
        raise HTTPException(
            status_code = 404,
            detail = "Không tìm thấy"
        )
    
    return {
        "status_code" : 200,
        "message": "Đã xóa thành công sinh viên"
    }
    # return {
    #     "status" :404,
    #     "message" : "không tìm thấy sinh viên"
    # } 
    
# Tạo API để cập nhật 1 sinh viên theo ID
@app.put("/students/{student_id}", tags=["Students"])
def update_student(student_id : int, payload: StudentSchema):
    student_find = next((std for std in student_dtb if std.get("id") == student_id), None)
    if student_find is None:
        raise HTTPException( status_code = 404, detail = "Không tìm thấy")
    
    student_find["username"] = payload.username
    student_find["password"] = payload.password
    student_find["age"] = payload.age
    student_find["status"] = payload.status

    return {
        "status_code": 202,
        "message": "Cập nhật thành công",
        "data": student_find
    }
