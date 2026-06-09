hang_hoa = [
    {
        "id": "OD001",
        "name": "Tran Minh Cuong",
        "price": 1500000,
        "khoang_cach": 25,
        "phi_van_chuyen": 40000,
        "sum": 1540000,
        "tuyen_duong": "Đường dài"
    }
]

def hien_thi(hang_hoa):
    for hang in hang_hoa:
        print(f'{hang["id"]:<6} | {hang["name"]:<20} | {hang["price"]:<10} | {hang["khoang_cach"]:<3} | {hang["phi_van_chuyen"]:<7} | {hang["sum"]:<10} | {hang["tuyen_duong"]}')

def thong_ke(hang_hoa):
    kc_ngan = 0
    kc_tb = 0
    kc_lon = 0
    kc_xa = 0
    for hang in hang_hoa:
        if kc_ngan < 5:
            tuyen_duong = "Hà Nội"
        elif kc_tb >= 5 or kc_tb < 15:
            tuyen_duong = "Nội vùng"
        elif kc_lon >= 15 or kc_lon < 50:
            tuyen_duong = "Đường dài"
        elif kc_xa >= 50:
            tuyen_duong = "Hỏa tốc liên tỉnh"

def tiep_nhan(hang_hoa):
    id = input("Nhập mã OD: ")
    if id == "":
        print("Mã đơn hàng không được để trống")
    name = input("Nhập tên người nhận: ")
    if name == "":
        print("Họ tên người nhận không được để trống")
    price = int(input("Nhập giá trị tiền hàng hóa: "))
    khoang_cach = int(input("Nhập khoảng cách: "))
    for hang in hang_hoa:
        if khoang_cach < 5:
            phi_van_chuyen = 15000
            tuyen_duong = "Hà Nội"
        elif khoang_cach >= 5 or khoang_cach < 15:
            phi_van_chuyen = 25000
            tuyen_duong = "Nội vùng"
        elif khoang_cach >= 15 or khoang_cach < 50:
            phi_van_chuyen = 40000
            tuyen_duong = "Đường dài"
        else:
            phi_van_chuyen = 80000
            tuyen_duong = "Hỏa tốc liên tỉnh"
    sum = price + phi_van_chuyen
    hang_hoa.append({
        "id": id,
        "name": name,
        "price": price,
        "khoang_cach": khoang_cach,
        "phi_van_chuyen": phi_van_chuyen,
        "sum": sum,
        "tuyen_duong": tuyen_duong
    })

def date(hang_hoa):
    for hang in hang_hoa:
        input_id = input("Nhập mã OD cần sửa: ")
        if input_id == hang["id"]:
            input_name = input("Nhập lại tên người dùng: ")
            input_price = input("Nhập lại giá tiền hàng hóa: ")
            input_khoang_cach = int(input("Nhập lại khoảng cách giao hàng: "))
            

while True:
    choice = input('''
MENU HÀNG HÓA
1. Hiện thị danh sách đơn hàng
2. Tiếp nhận đơn hàng mới
3. Cập nhập thông tin giao hàng
4. Hủy đơn hàng
5. Tìm kiếm đơn hàng
6. Thống kê phân loại tuyến giao
7. Định vị và phân tuyến tự động
8. Thoát chương trình
Nhập lựa chọn: ''')
    match choice:
        case '1':
            hien_thi(hang_hoa)
        case '2':
            tiep_nhan(hang_hoa)
        case '6':
            thong_ke(hang_hoa)
        case '8':
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!")