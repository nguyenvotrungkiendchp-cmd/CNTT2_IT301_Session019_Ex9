# phân tích và thiết kế bộ sắp xếp kết quả tìm chuyến
## 1 input / output
| hàm | đầu vào (kiểu dữ liệu) | trả về khi hợp lệ | trả về trong các bẫy |
| `merge_sort_by` | `items` là `list` các phần tử và `key` là hàm lấy khóa | `list` mới xếp tăng theo `key` | bẫy 2 giữ thứ tự gốc khi bằng khóa bẫy 3 không sửa `items` bẫy 4 `[]` trả `[]` mới và `[x]` trả `[x]` mới bẫy 5 20000 phần tử chạy dưới 2 giây |
| `sort_trips` | `trips` là `list` các `tuple` `(mã giờ giá điểm)` và `criterion` là `str` | `list` mới các `tuple` đã xếp theo cột tương ứng | bẫy 1 bỏ khoảng trắng và viết thường `criterion` nếu sai trả `Tiêu chí không hợp lệ: <tên đã chuẩn hóa>` bẫy 2 giữ thứ tự mở bán kể cả khi chọn `đánh giá cao` bẫy 3 không sửa `trips` bẫy 4 `[]` trả `[]` và 1 chuyến trả list mới gồm 1 chuyến đó bẫy 5 20000 chuyến xong dưới 2 giây |
| `summary` | `trips` là `list` các `tuple` và `criterion` là `str` | chuỗi `<tiêu chí đã chuẩn hóa>: <các mã cách nhau bởi dấu phẩy>` | bẫy 1 chuẩn hóa tên tiêu chí ở đầu chuỗi hoặc báo lỗi nếu tiêu chí sai bẫy 2 thứ tự mã giữ nguyên thứ tự mở bán khi bằng nhau bẫy 3 không sửa `trips` bẫy 4 `[]` trả `Không có chuyến` và 1 chuyến trả `<tiêu chí>: <mã>` bẫy 5 ghép chuỗi 20000 mã nhanh |
## 2 giải thuật `merge_sort_by` và lưu đồ
các bước của `merge_sort_by(items, key)`:
- b1 nếu độ dài `items` nhỏ hơn hoặc bằng 1 thì trả về `list(items)` để tạo list mới
- b2 tìm vị trí giữa `mid = len(items) // 2` rồi chia thành nửa trái `items[:mid]` và nửa phải `items[mid:]`
- b3 gọi đệ quy `merge_sort_by` cho nửa trái được `left` và nửa phải được `right`
- b4 trộn `left` và `right` bằng hai chỉ số `i = 0` và `j = 0` nếu `key(left[i]) <= key(right[j])` thì lấy `left[i]` ngược lại lấy `right[j]`
- b5 chép nốt phần còn lại của `left` hoặc `right` vào `result` rồi trả về `result`
dòng bảo đảm tính ổn định là dòng `if key(left[i]) <= key(right[j]):` trong hàm `_merge` vì dùng dấu `<=` nên khi hai phần tử bằng khóa phần tử bên trái luôn được lấy trước giữ đúng thứ tự ban đầu
```mermaid
flowchart TD
    A["bắt đầu merge_sort_by(items, key)"] --> B{"len(items) <= 1"}
    B -- "đúng" --> C["trả về list(items)"]
    B -- "sai" --> D["chia mid = len(items) // 2"]
    D --> E["left = merge_sort_by(items[:mid], key)"]
    D --> F["right = merge_sort_by(items[mid:], key)"]
    E --> G["trộn left và right với điều kiện key(left[i]) <= key(right[j])"]
    F --> G
    G --> H["chép phần còn lại rồi trả về result"]
```
## 3 chiều giảm mà vẫn ổn định
so sánh hai cách xếp giảm dần cho tiêu chí `đánh giá cao`:
- cách đổi dấu khóa dùng `key = lambda trip: -trip[3]` rồi vẫn dùng `merge_sort_by` xếp tăng theo số âm nên số điểm lớn nhất thành số âm nhỏ nhất đứng đầu khi bằng điểm thì số âm bằng nhau và phép `<=` vẫn lấy phần tử bên trái trước nên giữ nguyên thứ tự mở bán
- cách xếp tăng rồi đảo ngược list kết quả nếu xếp tăng trước thì thứ tự các chuyến bằng điểm là thứ tự mở bán nhưng khi đảo ngược toàn bộ list thì các chuyến bằng điểm cũng bị lật ngược lại làm sai quy định hiển thị
chạy tay trên ba chuyến cùng điểm `4.6` theo thứ tự mở bán là `FT105` rồi `FT103` rồi `FT110`:
- dùng đổi dấu khóa thành `-4.6` cho cả ba chuyến khi trộn `FT105` đứng trước `FT103` đứng trước `FT110` kết quả là `FT105 FT103 FT110` đúng thứ tự mở bán
- dùng xếp tăng rồi đảo ngược sau khi xếp tăng được `FT105 FT103 FT110` lúc đảo ngược bị thành `FT110 FT103 FT105` sai thứ tự mở bán
## 4 cây chia và các lần trộn (giá tăng)
sáu chuyến ban đầu theo cặp `(mã giá)` là `FT105(290) FT101(250) FT108(290) FT103(250) FT102(310) FT110(275)`
quá trình chia đôi:
- mức 0 `[FT105(290) FT101(250) FT108(290) FT103(250) FT102(310) FT110(275)]`
- mức 1 trái `[FT105(290) FT101(250) FT108(290)]` và phải `[FT103(250) FT102(310) FT110(275)]`
- mức 2 nhánh trái `[FT105(290)]` và `[FT101(250) FT108(290)]` rồi tách tiếp thành `[FT101(250)]` và `[FT108(290)]`
- mức 2 nhánh phải `[FT103(250)]` và `[FT102(310) FT110(275)]` rồi tách tiếp thành `[FT102(310)]` và `[FT110(275)]`
quá trình trộn lên:
- trộn `[FT101(250)]` và `[FT108(290)]` được `[FT101(250) FT108(290)]`
- trộn `[FT105(290)]` và `[FT101(250) FT108(290)]` vì `290 <= 290` nên `FT105` đứng trước `FT108` được `[FT101(250) FT105(290) FT108(290)]`
- trộn `[FT102(310)]` và `[FT110(275)]` được `[FT110(275) FT102(310)]`
- trộn `[FT103(250)]` và `[FT110(275) FT102(310)]` được `[FT103(250) FT110(275) FT102(310)]`
- trộn cuối `[FT101(250) FT105(290) FT108(290)]` và `[FT103(250) FT110(275) FT102(310)]` vì `250 <= 250` nên `FT101` trước `FT103` kết quả cuối là `[FT101(250) FT103(250) FT110(275) FT105(290) FT108(290) FT102(310)]`
## 5 bộ dữ liệu thử
| đầu vào | kết quả mong đợi | kết quả chạy thật |
|---|---|---|
| `summary(TRIPS "  Giờ Sớm ")` (bẫy 1) | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` |
| `sort_trips(TRIPS " Rẻ ")` (bẫy 1) | `Tiêu chí không hợp lệ: rẻ` | `Tiêu chí không hợp lệ: rẻ` |
| `summary(TRIPS "giá tăng")` và `summary(TRIPS "đánh giá cao")` (bẫy 2) | `FT105` trước `FT108` và `FT105` trước `FT103` trước `FT110` | `giá tăng: FT101, FT103, FT110, FT105, FT108, FT102` và `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` |
| `ranked = sort_trips(trips "giá tăng")` (bẫy 3) | `trips` giữ nguyên và `ranked is not trips` | `trips` giữ nguyên thứ tự gốc và `ranked` là list mới |
| `summary([] "giờ sớm")` và `sort_trips([TRIPS[0]] "đánh giá cao")` (bẫy 4) | `Không có chuyến` và `[TRIPS[0]]` | `Không có chuyến` và `[('FT105', '13:00', 290, 4.6)]` |
| `sort_trips(trips_20000 "giá tăng")` (bẫy 5) | chạy xong dưới 2 giây và đúng kết quả | chạy xong trong khoảng 0.11 giây và khớp hoàn toàn |
## 6 độ phức tạp
- độ phức tạp thời gian của `sort_trips` là `O(n log n)` trong mọi trường hợp vì luôn chia đôi mảng qua `log n` tầng và mỗi tầng trộn tốn `O(n)` bước
- độ phức tạp bộ nhớ phụ là `O(n)` vì cần tạo các list tạm `left` `right` và `result` khi chia và trộn
- với `n = 20000` số phép so sánh của merge sort vào khoảng `n * log2(n) ≈ 20000 * 14.3 ≈ 286000` phép so sánh
- trong khi đó insertion sort ở trường hợp xấu nhất cần khoảng `n * (n - 1) / 2 ≈ 20000 * 19999 / 2 ≈ 200000000` phép so sánh nhiều hơn gấp khoảng 700 lần nên merge sort nhanh hơn rất nhiều
