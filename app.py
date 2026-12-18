# 1. Khai bao thu vien
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 2. Cai dat trang web
st.set_page_config(page_title="Quan ly diem sinh vien")

# 3. Hien thi tieu de
st.title("QUAN LY DIEM SINH VIEN")

# 4. Tao du lieu 10 sinh vien
data = {
    "Ho_ten": [
        "Nguyen Van An",
        "Tran Thi Binh",
        "Le Thuy Chi",
        "Pham Quoc Dung",
        "Pham Thi Ha",
        "Nguyen Ngoc Lan",
        "Tran Quang Minh",
        "Nguyen Hoai Nam",
        "Mai Hoang Phuc",
        "Cao Thuy Trang"
    ],

    "Chuyen_can": [8, 9, 7, 10, 8, 10, 6, 7, 9, 8],

    "Giua_ky": [7, 8, 6, 7, 9, 9, 7, 8, 7, 9],

    "Cuoi_ky": [8, 9, 8, 7, 9, 9, 6, 7, 8, 10]
}

# 5. Tao DataFrame
df = pd.DataFrame(data)

# 6. Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

df["Tong_ket"] = df["Tong_ket"].round(2)

# 7. Xep loai sinh vien
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 8. Hien thi bang diem
st.header("1. Bang diem sinh vien")
st.dataframe(df)

# 9. Thong ke diem
st.header("2. Thong ke ket qua hoc tap")

diem_tb = df["Tong_ket"].mean()

cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]

so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

st.write("Diem trung binh:", round(diem_tb, 2))
st.write("Sinh vien diem cao nhat:", cao_nhat["Ho_ten"])
st.write("Sinh vien diem thap nhat:", thap_nhat["Ho_ten"])
st.write("So sinh vien dat:", so_sinh_vien_dat)

# 10. Chon sinh vien
st.header("3. Tra cuu diem sinh vien")

ten_chon = st.selectbox(
    "Chon sinh vien:",
    df["Ho_ten"]
)

sinh_vien = df[df["Ho_ten"] == ten_chon].iloc[0]

st.write("Ho ten:", sinh_vien["Ho_ten"])
st.write("Chuyen can:", sinh_vien["Chuyen_can"])
st.write("Giua ky:", sinh_vien["Giua_ky"])
st.write("Cuoi ky:", sinh_vien["Cuoi_ky"])
st.write("Tong ket:", sinh_vien["Tong_ket"])
st.write("Xep loai:", sinh_vien["Xep_loai"])

# 11. Ve bieu do
st.header("4. Bieu do diem tong ket")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])

ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlabel("Ho ten sinh vien")
ax.set_ylabel("Diem tong ket")

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

# 12. Thong tin nguoi thuc hien
st.divider()

st.caption("Nguoi thuc hien: NGUYEN YEN NHI")
st.caption("MSSV: 082308012933")
