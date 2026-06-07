"""
E-COMMERCE ANALYTICS SYSTEM - Hệ thống Phân Tích Bán Hàng
Chức năng: Hiển thị sản phẩm, sắp xếp, tính giá trị kho
Kỹ thuật: format_map, F-String, list.sort(key=...), functools.reduce
"""

from functools import reduce

# ============================================================================
# GLOBAL VARIABLES
# ============================================================================

product_list = [
	"P01-Tai Nghe Bluetooth-550000-4.5",
	"P02-Chuột Không Dây-250000-4.8",
	"P03-Bàn Phím Cơ-850000-4.5"
]


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def parse_product(product_string):
	"""
	Tách chuỗi sản phẩm thành các thành phần.
	
	Args:
		product_string (str): Chuỗi định dạng "MãSP-Tên-Giá-ĐánhGiá"
	
	Returns:
		dict: Từ điển chứa {id, name, price, rating}
		None: Nếu định dạng sai
	"""
	try:
		parts = product_string.split('-')
		
		# Kiểm tra xem có đủ 4 trường không
		if len(parts) != 4:
			raise IndexError(f"Thiếu trường dữ liệu, sản phẩm có {len(parts)} trường, cần 4 trường")
		
		product_id, name, price, rating = parts
		
		# Kiểm tra giá tiền có phải số không
		if not price.isdigit():
			raise ValueError(f"Giá tiền '{price}' không hợp lệ (không phải số)")
		
		# Tạo từ điển để sử dụng format_map
		return {
			'id': product_id,
			'name': name,
			'price': int(price),
			'rating': float(rating)
		}
	
	except (IndexError, ValueError) as e:
		return None


def validate_and_parse_products(products):
	"""
	Kiểm tra và phân tích danh sách sản phẩm.
	Bỏ qua những sản phẩm có lỗi định dạng.
	
	Args:
		products (list): Danh sách sản phẩm
	
	Returns:
		list: Danh sách từ điển sản phẩm hợp lệ
	"""
	valid_products = []
	
	for product_string in products:
		parsed = parse_product(product_string)
		
		if parsed is None:
			# Trích xuất mã sản phẩm nếu có thể
			try:
				product_id = product_string.split('-')[0]
				print(f"Bỏ qua sản phẩm {product_id} do sai cấu trúc dữ liệu")
			except:
				print(f"Bỏ qua sản phẩm do sai cấu trúc dữ liệu")
		else:
			valid_products.append((product_string, parsed))
	
	return valid_products


# ============================================================================
# MAIN FUNCTIONS
# ============================================================================

def showMenu():
	"""Hiển thị menu chính"""
	print("""
	============= E-COMMERCE ANALYTICS =============
	1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
	2. Sắp xếp sản phẩm thông minh (sort key)
	3. Tính tổng giá trị kho hàng (reduce)
	4. Đóng hệ thống
	================================================
	""")


def display_labels():
	"""
	Chức năng 1: Hiển thị tem nhãn sản phẩm.
	Sử dụng split('-'), format_map(), F-String với định dạng số.
	"""
	print("\n--- DANH SÁCH TEM NHÃN ---")
	
	# Kiểm tra danh sách có dữ liệu không
	if not product_list:
		print("Chưa có sản phẩm trong danh sách.")
		return
	
	# Lấy danh sách sản phẩm hợp lệ
	valid_products = validate_and_parse_products(product_list)
	
	if not valid_products:
		print("Không có sản phẩm hợp lệ để hiển thị.")
		return
	
	# Template chuỗi để sử dụng format_map
	label_template = "Mã: {id:<10} | Tên: {name:<20} | Giá: {price_formatted} VND | Rating: {rating}*"
	
	# In tem nhãn từng sản phẩm
	for original_string, parsed_data in valid_products:
		# Thêm trường giá đã được định dạng
		parsed_data['price_formatted'] = f"{parsed_data['price']:,}"
		
		# Sử dụng format_map() để in tem
		label = label_template.format_map(parsed_data)
		print(label)


def sort_products():
	"""
	Chức năng 2: Sắp xếp sản phẩm thông minh.
	Ưu tiên: Rating (cao→thấp), rồi Giá (thấp→cao).
	"""
	global product_list
	
	print("\n--- SẮP XẾP SẢN PHẨM ---")
	
	if not product_list:
		print("Chưa có sản phẩm trong danh sách.")
		return
	
	# Lấy danh sách sản phẩm hợp lệ
	valid_products = validate_and_parse_products(product_list)
	
	if not valid_products:
		print("Không có sản phẩm hợp lệ để sắp xếp.")
		return
	
	# Trích xuất chỉ các sản phẩm hợp lệ từ product_list
	valid_original_strings = [original_string for original_string, _ in valid_products]
	
	# Sắp xếp sử dụng sort(key=...) với lambda
	# Key trả về tuple: (Rating DESC, Giá ASC) = (-rating, price)
	valid_original_strings.sort(
		key=lambda x: (
			-float(x.split('-')[3]),  # Rating từ cao xuống (âm để đảo chiều)
			int(x.split('-')[2])      # Giá từ thấp đến cao
		)
	)
	
	# Cập nhật product_list (giữ nguyên sản phẩm lỗi ở cuối)
	product_list = valid_original_strings + [p for p in product_list if p not in valid_original_strings]
	
	print("Đã sắp xếp thành công! Cập nhật danh sách:")
	for index, product in enumerate(valid_original_strings, start=1):
		print(f"{index}. {product}")


def calculate_total_inventory_value():
	"""
	Chức năng 3: Tính tổng giá trị kho hàng.
	Sử dụng List Comprehension và functools.reduce().
	"""
	print("\n--- TỔNG GIÁ TRỊ KHO ---")
	
	if not product_list:
		print("Chưa có sản phẩm trong danh sách.")
		return
	
	# Lấy danh sách sản phẩm hợp lệ
	valid_products = validate_and_parse_products(product_list)
	
	if not valid_products:
		print("Không có sản phẩm hợp lệ để tính tổng.")
		return
	
	# List Comprehension: Trích xuất giá từ sản phẩm hợp lệ
	prices = [parsed_data['price'] for _, parsed_data in valid_products]
	
	# Sử dụng functools.reduce() để cộng dồn
	total_value = reduce(lambda a, b: a + b, prices, 0)
	
	# In kết quả với F-String định dạng số
	print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")


def exit_system():
	"""Chức năng 4: Đóng hệ thống"""
	print("\n--- ĐÓNG HỆ THỐNG ---")
	print("Cảm ơn bạn đã sử dụng E-Commerce Analytics!")
	print("Chương trình kết thúc.")


# ============================================================================
# MAIN PROGRAM
# ============================================================================

while True:
	showMenu()
	choose = input("Chọn chức năng (1-4): ").strip()
	
	try:
		choose = int(choose)
	except ValueError:
		print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!\n")
		continue
	
	match choose:
		case 1:
			display_labels()
		
		case 2:
			sort_products()
		
		case 3:
			calculate_total_inventory_value()
		
		case 4:
			exit_system()
			break
		
		case _:
			print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!\n")