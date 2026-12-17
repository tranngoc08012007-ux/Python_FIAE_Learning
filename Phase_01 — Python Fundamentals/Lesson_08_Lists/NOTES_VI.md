# Ghi chú học tập — Lesson 08: Lists

## 1. Mục tiêu bài học

List (danh sách) cho phép lưu nhiều giá trị trong cùng một biến. Đây là một trong những cấu trúc dữ liệu cơ bản và được sử dụng thường xuyên trong Python.

Sau bài này, cần nắm được:
- Cách tạo list và truy cập phần tử.
- Cách lấy một phần hoặc một nhóm phần tử bằng slicing.
- Cách thêm, sửa và xóa dữ liệu.
- Các phương thức và hàm thường dùng với list.

Lưu ý về thứ tự học: bài này tập trung vào thao tác với list. Việc duyệt list bằng vòng lặp và List Comprehension sẽ học sau khi đã nắm vòng lặp.

## 2. Tạo list

```python
languages = ["Python", "Java", "C++"]
scores = [8, 9, 10]
empty_list = []
```

- List được đặt trong dấu ngoặc vuông `[]`.
- Các phần tử được ngăn cách bằng dấu phẩy.
- Một list có thể chứa nhiều kiểu dữ liệu, nhưng trong thực tế nên giữ dữ liệu cùng mục đích và dễ hiểu.
- List rỗng `[]` hữu ích khi cần tạo một danh sách trước rồi thêm dữ liệu sau.

## 3. Indexing — Truy cập phần tử

Python bắt đầu đếm index từ `0`.

| Phần tử | Index thường | Index âm |
|---|---:|---:|
| `"Python"` | 0 | -3 |
| `"Java"` | 1 | -2 |
| `"C++"` | 2 | -1 |

```python
languages = ["Python", "Java", "C++"]

print(languages[0])   # Python
print(languages[-1])  # C++
```

Điểm cần nhớ:
- `list[0]` là phần tử đầu tiên.
- `list[-1]` là phần tử cuối cùng.
- Truy cập index không tồn tại sẽ gây `IndexError`.

## 4. Slicing — Cắt list

Cú pháp:

```python
list[start:stop:step]
```

- `start`: vị trí bắt đầu, được lấy.
- `stop`: vị trí kết thúc, không được lấy.
- `step`: bước nhảy, mặc định là `1`.
- Có thể bỏ trống một số thành phần.

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])  # [20, 30, 40]
print(numbers[:3])   # [10, 20, 30]
print(numbers[3:])   # [40, 50, 60]
print(numbers[::2])  # [10, 30, 50]
print(numbers[::-1]) # [60, 50, 40, 30, 20, 10]
```

Lỗi dễ gặp: nghĩ rằng `numbers[1:4]` lấy cả index `4`. Thực tế, vị trí `stop` luôn bị loại trừ.

## 5. List có thể thay đổi (Mutable)

List là kiểu dữ liệu mutable: ta có thể thay đổi nội dung sau khi tạo.

### 5.1. Sửa một phần tử

```python
languages = ["Python", "Java", "C++"]
languages[1] = "JavaScript"
```

### 5.2. Thêm phần tử

| Phương thức | Công dụng | Ví dụ |
|---|---|---|
| `append(x)` | Thêm một phần tử vào cuối | `items.append("pen")` |
| `insert(i, x)` | Thêm phần tử tại index cụ thể | `items.insert(1, "pen")` |
| `extend(iterable)` | Thêm nhiều phần tử từ một iterable | `items.extend(["pen", "book"])` |

Phân biệt `append()` và `extend()`:

```python
items = ["a", "b"]
items.append(["c", "d"])
print(items)  # ["a", "b", ["c", "d"]]
```

`append()` thêm đối tượng được truyền vào như một phần tử duy nhất.

```python
items = ["a", "b"]
items.extend(["c", "d"])
print(items)  # ["a", "b", "c", "d"]
```

`extend()` thêm từng phần tử của iterable vào list.

## 6. Xóa phần tử

| Phương thức | Công dụng | Lưu ý |
|---|---|---|
| `remove(value)` | Xóa lần xuất hiện đầu tiên của giá trị | Báo `ValueError` nếu không tìm thấy |
| `pop(index)` | Xóa và trả về phần tử tại index | Bỏ index thì xóa phần tử cuối |
| `clear()` | Xóa toàn bộ phần tử | List vẫn tồn tại |

```python
items = ["pen", "book", "ruler"]

items.remove("book")
last_item = items.pop()
items.clear()
```

Không nên nhầm:
- `remove()` nhận giá trị cần xóa.
- `pop()` nhận index cần xóa và trả về phần tử đã xóa.

## 7. Kiểm tra và tìm kiếm

```python
devices = ["laptop", "phone", "tablet", "phone"]

print("phone" in devices)       # True
print("camera" not in devices)  # True
print(devices.count("phone"))   # 2
print(devices.index("tablet"))  # 2
```

- `in`: kiểm tra một giá trị có nằm trong list không.
- `not in`: kiểm tra một giá trị không nằm trong list.
- `count(value)`: đếm số lần xuất hiện.
- `index(value)`: trả về index của lần xuất hiện đầu tiên; nếu không có sẽ báo `ValueError`.

## 8. Sắp xếp và đảo thứ tự

```python
scores = [78, 92, 65, 88]

scores.sort()
print(scores)  # [65, 78, 88, 92]

scores.sort(reverse=True)
print(scores)  # [92, 88, 78, 65]

scores.reverse()
print(scores)  # Đảo thứ tự hiện tại
```

Điểm quan trọng:
- `sort()` sắp xếp trực tiếp list ban đầu.
- `sort(reverse=True)` sắp xếp giảm dần.
- `reverse()` chỉ đảo thứ tự hiện tại, không có nghĩa là sắp xếp giảm dần.
- Các phương thức này thay đổi list tại chỗ và trả về `None`.

## 9. Các hàm hữu ích

| Hàm | Công dụng |
|---|---|
| `len(my_list)` | Số lượng phần tử |
| `min(my_list)` | Giá trị nhỏ nhất |
| `max(my_list)` | Giá trị lớn nhất |
| `sum(my_list)` | Tổng các giá trị số |

Ví dụ:

```python
expenses = [120, 95, 150, 80]

print(len(expenses))  # 4
print(min(expenses))  # 80
print(max(expenses))  # 150
print(sum(expenses))  # 445
```

Lưu ý: `min()`, `max()` và `sum()` cần dữ liệu phù hợp. Với `sum()`, thông thường list phải chứa các giá trị số.

## 10. Lỗi thường gặp

| Lỗi | Nguyên nhân | Cách tránh |
|---|---|---|
| `IndexError` | Truy cập index không tồn tại | Kiểm tra độ dài bằng `len()` |
| `ValueError` với `remove()` | Giá trị không có trong list | Kiểm tra bằng `in` trước khi xóa |
| `ValueError` với `index()` | Giá trị không có trong list | Kiểm tra bằng `in` trước khi tìm index |
| Nhầm `append()` và `extend()` | Một hàm thêm một đối tượng, hàm kia thêm từng phần tử | Quan sát kết quả sau mỗi thao tác |
| Nghĩ `reverse()` là sort giảm dần | Hai phương thức có mục đích khác nhau | Dùng `sort(reverse=True)` để sắp xếp giảm dần |
| Nghĩ slicing lấy cả `stop` | Quên rằng `stop` không được bao gồm | Nhớ quy tắc start-inclusive, stop-exclusive |

## 11. Tóm tắt nhanh

- List lưu nhiều giá trị trong một biến và có thể thay đổi.
- Index bắt đầu từ `0`; index âm truy cập từ cuối.
- Slicing dùng `list[start:stop:step]`, trong đó `stop` không được lấy.
- `append()` thêm một phần tử; `extend()` thêm các phần tử từ iterable.
- `remove()` xóa theo giá trị; `pop()` xóa theo index và trả về phần tử.
- `sort()` sắp xếp; `reverse()` đảo thứ tự hiện tại.
- `len()`, `min()`, `max()`, `sum()` là các hàm hữu ích khi làm việc với dữ liệu số.

## 12. Tự kiểm tra

1. Vì sao phần tử đầu tiên có index `0` chứ không phải `1`?
2. Kết quả của `numbers[1:4]` với `numbers = [10, 20, 30, 40, 50]` là gì?
3. Sự khác nhau giữa `append()` và `extend()` là gì?
4. Sự khác nhau giữa `remove()` và `pop()` là gì?
5. `reverse()` có tự sắp xếp list theo thứ tự giảm dần không?
6. Vì sao `sort()` trả về `None` thay vì trả về list đã sắp xếp?

Đáp án gợi ý:
1. Python dùng hệ thống zero-based indexing.
2. `[20, 30, 40]`.
3. `append()` thêm một đối tượng; `extend()` thêm từng phần tử của iterable.
4. `remove()` xóa theo giá trị; `pop()` xóa theo index và trả về phần tử.
5. Không. Nó chỉ đảo thứ tự hiện tại.
6. Vì `sort()` thay đổi list trực tiếp (in-place).
