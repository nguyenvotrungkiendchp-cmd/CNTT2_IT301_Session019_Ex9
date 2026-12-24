# phan tich bai sap xep chuyen xe

## 1 input va output

### ham merge_sort_by

- input la list items va ham key de lay gia tri can so sanh
- output la mot list moi duoc sap xep tang dan theo key
- neu list rong hoac co mot phan tu thi tra ve list moi co noi dung tuong ung
- du lieu goc khong bi thay doi

### ham sort_trips

- input la list cac tuple gom ma chuyen gio khoi hanh gia ve va diem danh gia cung voi ten tieu chi
- ham chuan hoa tieu chi bang cach bo khoang trang hai dau va doi thanh chu thuong
- gia tang dung cot 2 va sap xep tang
- gio som dung cot 1 va sap xep tang
- danh gia cao dung cot 3 va sap xep giam
- tieu chi khong hop le thi tra ve thong bao tieu chi khong hop le kem ten da chuan hoa
- list rong tra ve list moi rong va mot chuyen tra ve list moi co mot chuyen

### ham summary

- input la list chuyen va ten tieu chi
- neu tieu chi sai thi tra ve dung thong bao tu sort_trips
- neu list rong thi tra ve khong co chuyen
- neu hop le thi tra ve ten tieu chi da chuan hoa va danh sach ma chuyen theo thu tu sap xep

## 2 cac buoc merge sort

- b1 neu list co khong qua mot phan tu thi tao list moi va tra ve
- b2 chia list thanh hai nua
- b3 goi de quy de sap xep nua ben trai
- b4 goi de quy de sap xep nua ben phai
- b5 so sanh phan tu dau cua hai nua va dua phan tu nho hon vao list ket qua
- b6 neu hai khoa bang nhau thi lay phan tu ben trai truoc de giu thu tu mo ban
- b7 dua cac phan tu con lai vao ket qua
- b8 tra ve list ket qua

dieu kien key cua ben trai nho hon hoac bang key ben phai chinh la dong giu tinh on dinh

## 3 luu do

```mermaid
flowchart TD
    A[bat dau] --> B{list co toi da mot phan tu}
    B -- co --> C[tra ve list moi]
    B -- khong --> D[chia list lam hai]
    D --> E[merge sort nua trai]
    D --> F[merge sort nua phai]
    E --> G[tron hai nua]
    F --> G
    G --> H{hai khoa bang nhau}
    H -- co --> I[lay phan tu ben trai truoc]
    H -- khong --> J[lay phan tu co khoa nho hon]
    I --> K[dua phan tu con lai vao]
    J --> K
    K --> L[tra ve ket qua]
```

## 4 sap xep giam nhung van on dinh

co hai cach thuong gap la sap xep tang roi dao nguoc ca list va doi dau khoa de sap xep

neu dao nguoc ca list thi cac chuyen cung diem 4.6 se bi doi thu tu tu FT105 FT103 FT110 thanh FT110 FT103 FT105

cach dung la doi dau diem danh gia khi tao khoa

vi du diem 4.9 thanh -4.9 va 4.6 thanh -4.6 khi sap xep tang thi diem cao hon se dung truoc

khi ba chuyen co cung diem 4.6 thi khoa cua chung cung bang -4.6 nen merge sort lay chuyen ben trai truoc va giu thu tu FT105 FT103 FT110

## 5 cay chia va tron khi sap xep gia tang

du lieu ban dau la FT105 FT101 FT108 FT103 FT102 FT110

```text
                         [105 101 108 103 102 110]
                         /                     \\
                 [105 101 108]               [103 102 110]
                  /        \\                  /        \\
              [105]      [101 108]         [103]      [102 110]
                         /    \\                       /    \\
                      [101]  [108]                  [102]  [110]

tron ben trai theo gia
[101 108] sau do [101 108 105]

tron ben phai theo gia
[102 110] sau do [110 102 103]

tron cuoi cung
[101 103 110 105 108 102]
```

## 6 bo du lieu thu

| dau vao | ket qua mong doi | ket qua chay that |
|---|---|---|
| gia tang voi 6 chuyen mau | FT101 FT103 FT110 FT105 FT108 FT102 | FT101 FT103 FT110 FT105 FT108 FT102 |
| gio som voi 6 chuyen mau | FT101 FT108 FT102 FT103 FT110 FT105 | FT101 FT108 FT102 FT103 FT110 FT105 |
| danh gia cao voi 6 chuyen mau | FT108 FT101 FT102 FT105 FT103 FT110 | FT108 FT101 FT102 FT105 FT103 FT110 |
| tieu chi viet hoa va co khoang trang | ket qua giong gia tang | ket qua giong gia tang |
| tieu chi moi nhat | tieu chi khong hop le moi nhat | tieu chi khong hop le moi nhat |
| list rong | khong co chuyen | khong co chuyen |
| mot chuyen | list moi gom dung chuyen do | list moi gom dung chuyen do |
| hai chuyen cung gia | giu chuyen mo ban truoc dung truoc | giu chuyen mo ban truoc dung truoc |

## 7 do phuc tap

merge sort chia list thanh cac nua nen co log2 n tang va moi tang tron toi da n phan tu

thoi gian la O(n log n) va bo nho phu la O(n) de tao cac list trung gian

voi 20000 chuyen thi log2 cua 20000 xap xi 14.3 nen so phep so sanh uoc luong khoang 20000 nhan 14.3 bang 286000

insertion sort o truong hop xau nhat can n nhan n tru 1 roi chia 2 phep so sanh

voi 20000 chuyen thi khoang 199990000 phep so sanh

merge sort phu hop hon voi danh sach lon vi so phep so sanh tang theo n log n thay vi n binh phuong
