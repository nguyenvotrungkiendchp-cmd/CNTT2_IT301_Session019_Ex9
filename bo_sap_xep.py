"""bo sap xep ket qua tim chuyen cua futa"""

CRITERIA = {"giá tăng": 2, "giờ sớm": 1, "đánh giá cao": 3}


def normalize(text):
    """bo khoang trang hai dau va doi chu thuong"""
    return text.strip().lower()


def merge_sort_by(items, key):
    """tra ve list moi duoc sap xep tang va on dinh"""
    if len(items) <= 1:
        return list(items)

    middle = len(items) // 2
    left = merge_sort_by(items[:middle], key)
    right = merge_sort_by(items[middle:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        # lay phan tu ben trai khi hai khoa bang nhau de giu thu tu ban dau
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def sort_trips(trips, criterion):
    """sap xep chuyen theo tieu chi da chuan hoa"""
    normalized = normalize(criterion)

    if normalized not in CRITERIA:
        return f"Tiêu chí không hợp lệ: {normalized}"

    column = CRITERIA[normalized]

    if normalized == "đánh giá cao":
        return merge_sort_by(trips, lambda trip: -trip[column])

    return merge_sort_by(trips, lambda trip: trip[column])


def summary(trips, criterion):
    """tao dong hien thi ket qua tim chuyen"""
    ranked = sort_trips(trips, criterion)

    if isinstance(ranked, str):
        return ranked

    if len(ranked) == 0:
        return "Không có chuyến"

    normalized = normalize(criterion)
    codes = ", ".join(trip[0] for trip in ranked)
    return f"{normalized}: {codes}"


if __name__ == "__main__":
    trips = [("FT105", "13:00", 290, 4.6), ("FT101", "05:30", 250, 4.8), ("FT108", "06:30", 290, 4.9),
             ("FT103", "09:15", 250, 4.6), ("FT102", "07:00", 310, 4.8), ("FT110", "10:00", 275, 4.6)]
    for criterion in ("giá tăng", "  Giờ Sớm ", "đánh giá cao", "mới nhất"):
        print(summary(trips, criterion))
    print(summary([], "giá tăng"))
    print("List gốc:", ", ".join(t[0] for t in trips))
}