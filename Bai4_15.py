print("Sinh vien: Hoang Trong Khoi")
print("Ma so SV : 245752021610117")
print("###########################")
#################################
chuoi_nhap = input("Nhap cac tu tieng Anh (cach nhau boi dau cach): ")
ds_tu = chuoi_nhap.split()

ds_tu.sort()

print(", ".join(ds_tu))
