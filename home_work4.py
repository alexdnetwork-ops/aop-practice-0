class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    #Додавання елемента в кінець
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    #Додавання елемента на початок
    def prepend(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self.size += 1

    #Видалення першого елемента
    def pop_first(self):
        if self.head is None:
            raise IndexError("Список порожній")

        data = self.head.data
        self.head = self.head.next
        self.size -= 1

        if self.head is None:
            self.tail = None

        return data

    #Видалення останнього елемента
    def pop(self):
        if self.head is None:
            raise IndexError("Список порожній")

        data = self.tail.data

        if self.head is self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head

            while current.next is not self.tail:
                current = current.next

            current.next = None
            self.tail = current

        self.size -= 1
        return data

    #Перетворення на звичайний список
    def to_list(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.data)
            current = current.next

        return result

    #Повернення кількості елементів
    def __len__(self):
        return self.size

    #Перетворення списку на рядок
    def __str__(self):
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.data))
            current = current.next

        return " -> ".join(elements)


if __name__ == '__main__':
    #Послідовність дій
    linked_list = LinkedList()
    linked_list.append(10)
    linked_list.append(20)
    linked_list.pop_first()
    linked_list.prepend(5)
    linked_list.append(40)
    linked_list.pop()

    print(f"Linked list: {linked_list}")
    print(f"Довжина: {len(linked_list)}")
    print(f"to_list(): {linked_list.to_list()}")

    print("-" * 30)

    #Самоперевірка: видалення єдиного елемента
    single_list = LinkedList()
    single_list.append(99)
    removed = single_list.pop()
    print(f"Повернуто: {removed}, список порожній (довжина: {len(single_list)})")

    #Самоперевірка: IndexError на порожньому списку
    empty_list = LinkedList()
    for name, action in [("pop_first", empty_list.pop_first), ("pop", empty_list.pop)]:
        try:
            action()
        except IndexError as error:
            print(f"{name}() на порожньому списку -> IndexError: {error}")