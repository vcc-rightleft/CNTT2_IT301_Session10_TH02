class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self.issued = 0

    def enqueue(self, value):
        new_node = Node(value)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        return self.head.value

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size


def incoming(queue, phone_text):
    phone = phone_text.strip()

    # Kiểm tra số điện thoại
    if (len(phone) != 10
            or not phone.isascii()
            or not phone.isdigit()
            or not phone.startswith("0")):
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    # Kiểm tra số đang trong hàng chờ
    current = queue.head

    while current is not None:
        if current.value[1] == phone:
            raise ValueError(
                f"Số {phone} đang trong hàng chờ"
            )

        current = current.next

    # Cấp mã cuộc gọi mới
    queue.issued += 1
    code = f"CG{queue.issued:03d}"

    call = (code, phone)
    queue.enqueue(call)

    return call


def answer(queue):
    if queue.is_empty():
        raise ValueError("Không có cuộc gọi đang chờ")

    return queue.dequeue()