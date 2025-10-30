
#Quản lý điểm học sinh

#Vòng lặp tạo thông tin học sinh
while True:
    try:
        n = int(input("Nhập vào số học sinh:"))
#Kiểm tra số lượng học sinh. Chỉ được nhập số
        if(n > 0) and (n < 45):
            break
        else:
            print("Số học sinh phải n > 0 và n<45. Vui lòng nhập lại!!!")
    except ValueError:
        print("Đây không phải là số. Vui lòng nhập lại!")
#Nhập điểm và kiểm tra điểm trung bình
diem = []
for i in range(n):
    d = float(input(f"Nhập vào điểm của học sinh thứ {i}: "))
    diem.append(d)
dtb = sum(diem)/len(diem)
print(f"Điểm trung bình của lớp: {dtb}")
#Lọc số điểm nhỏ nhất trong lớp
dmin = min(diem)
print(f"Học sinh có điểm thấp nhất là: {dmin}")
for i in range(n):
    if (dmin == diem[i]):
        print(f"Học sinh {i} có điểm thấp nhất lớp")
        break;
#Lọc số điểm lớn nhất trong lớp
dmax = max(diem)
print(f"Học sinh có điểm cao nhất là: {dmax}")
for i in range(n):
    if (dmax == diem[i]):
        print(f"Học sinh {i} có điểm cao nhất lớp")
        break;
#Thống kê số học sinh giỏi, khá, trung bình, yếu
tk = {"Giỏi": 0, "Khá": 0, "Trung bình": 0, "Yếu": 0}
for i in range(n):
    if(diem[i] >=8): tk["Giỏi"]+=1
    elif(diem[i] >=6): tk["Khá"]+=1
    elif(diem[i]>= 5): tk["Trung bình"]+=1
    else: tk["Yếu"]+=1
print("Thống kê số lượng học sinh")
for key, value in tk.items():
    print(f"\t{key} : {value}")
