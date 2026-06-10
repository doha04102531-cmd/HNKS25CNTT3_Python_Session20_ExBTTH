import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def find_ticket_by_id(tickets, ticket_id):
    """
    Tìm vé theo mã vé.
    """
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return None


def display_tickets(tickets):
    """
    Hiển thị danh sách vé.
    """
    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print(
        "Mã Vé | Tên Khách Hàng | Giá Vé | Chỗ Ngồi | Trạng Thái"
    )
    print("-" * 60)

    for ticket in tickets:
        try:
            seat = (
                f"{ticket['seat'][0]}-"
                f"{ticket['seat'][1]}"
            )

            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                f"{ticket['ticket_id']} | "
                f"{ticket['buyer_name']} | "
                f"{ticket['price']} | "
                f"{seat} | "
                f"{status}"
            )

        except KeyError as error:
            print(
                "Lỗi: Một vé đang bị thiếu dữ liệu,"
                " vui lòng kiểm tra lại."
            )

            logging.error(
                f"Missing key while displaying ticket: {error}"
            )

    print("-" * 60)

    logging.info("User viewed ticket list.")


def book_ticket(tickets):
    """
    Đặt vé mới.
    """
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").strip()

    if find_ticket_by_id(tickets, ticket_id):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")

        logging.warning(
            f"Duplicate ticket ID entered: {ticket_id}"
        )
        return

    buyer_name = input(
        "Nhập tên khách hàng: "
    ).strip()

    while True:
        try:
            price = float(
                input("Nhập giá vé: ")
            )

            if price <= 0:
                print(
                    "Giá vé phải lớn hơn 0. "
                    "Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:
            print(
                "Giá vé phải là số. "
                "Vui lòng nhập lại."
            )

            logging.warning(
                "Invalid price input while booking ticket"
            )

    seat_row = input(
        "Nhập khu vực ghế: "
    ).upper()

    while True:
        try:
            seat_number = int(
                input("Nhập số ghế: ")
            )

            break

        except ValueError:
            print(
                "Số ghế phải là số nguyên."
            )

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (
            seat_row,
            seat_number
        )
    }

    tickets.append(new_ticket)

    print(
        f"Thành công: Đã đặt vé "
        f"{ticket_id} cho khách hàng "
        f"{buyer_name}."
    )

    logging.info(
        f"Booked new ticket {ticket_id} "
        f"for {buyer_name}"
    )


def change_seat(tickets):
    """
    Đổi chỗ ngồi.
    """
    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input(
        "Nhập mã vé cần đổi chỗ: "
    )

    ticket = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if ticket is None:
        print(
            f"Không tìm thấy vé mang mã "
            f"{ticket_id}."
        )

        logging.warning(
            f"Change seat failed - "
            f"Ticket {ticket_id} not found"
        )
        return

    new_row = input(
        "Nhập khu vực ghế mới: "
    ).upper()

    while True:
        try:
            new_number = int(
                input(
                    "Nhập số ghế mới: "
                )
            )
            break

        except ValueError:
            print(
                "Số ghế phải là số nguyên. "
                "Vui lòng nhập lại."
            )

    ticket["seat"] = (
        new_row,
        new_number
    )

    print(
        f"Thành công: Đã đổi chỗ vé "
        f"{ticket_id} sang "
        f"{new_row}-{new_number}."
    )

    logging.info(
        f"Seat changed for ticket "
        f"{ticket_id} to "
        f"{new_row}-{new_number}"
    )


def cancel_ticket(tickets):
    """
    Hủy vé.
    """
    print("\n--- HỦY VÉ ---")

    ticket_id = input(
        "Nhập mã vé cần hủy: "
    )

    ticket = find_ticket_by_id(
        tickets,
        ticket_id
    )

    if ticket is None:
        print(
            f"Không tìm thấy vé mang mã "
            f"{ticket_id}."
        )

        logging.warning(
            f"Cancel ticket failed - "
            f"Ticket {ticket_id} not found"
        )
        return

    if ticket["status"] == "Cancelled":
        print(
            f"Vé {ticket_id} đã ở trạng thái "
            f"Cancelled trước đó."
        )
        return

    ticket["status"] = "Cancelled"

    print(
        f"Thành công: Vé "
        f"{ticket_id} đã được hủy."
    )

    logging.warning(
        f"Ticket {ticket_id} "
        f"has been cancelled."
    )


def calculate_total_revenue(ticket_list):
    """
    Tính tổng doanh thu.
    """
    total = 0.0

    for ticket in ticket_list:
        try:
            if ticket["status"] == "Booked":
                total += ticket["price"]

        except KeyError:
            return 0.0

    return total


def calculate_revenue(tickets):
    """
    Báo cáo doanh thu.
    """
    print("\n--- BÁO CÁO DOANH THU ---")

    booked_count = 0
    cancelled_count = 0

    try:
        for ticket in tickets:

            if ticket["status"] == "Booked":
                booked_count += 1

            elif ticket["status"] == "Cancelled":
                cancelled_count += 1

        total_revenue = (
            calculate_total_revenue(tickets)
        )

        print(
            f"Tổng số vé đã đặt: "
            f"{booked_count}"
        )

        print(
            f"Tổng số vé đã hủy: "
            f"{cancelled_count}"
        )

        print(
            f"Tổng doanh thu hợp lệ: "
            f"{total_revenue}"
        )

        logging.info(
            f"Revenue report generated. "
            f"Total: {total_revenue}"
        )

    except KeyError as error:
        print(
            "Lỗi: Một vé đang bị thiếu "
            "dữ liệu doanh thu."
        )

        logging.error(
            f"Missing key while calculating "
            f"revenue: {error}"
        )


def display_menu():
    """
    Hiển thị menu.
    """
    print(
        "\n=== HỆ THỐNG QUẢN LÝ VÉ "
        "RIKKEI ESPORTS ==="
    )

    print("1. Xem danh sách vé đã bán")
    print("2. Đặt vé mới")
    print("3. Đổi chỗ ngồi")
    print("4. Hủy vé")
    print("5. Báo cáo doanh thu")
    print("6. Thoát chương trình")

    print("=" * 40)


if __name__ == "__main__":

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        )

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":
            print(
                "Cảm ơn bạn đã sử dụng "
                "hệ thống quản lý vé "
                "Rikkei Esports."
            )

            logging.info(
                "Ticket management system closed."
            )

            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )
