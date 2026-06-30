class FlatIterator:

    def __init__(self, list_of_list):
        # Храним стек итераторов. Начинаем с итератора главного списка.
        self.stack = [iter(list_of_list)]

    def __iter__(self):
        return self

    def __next__(self):
        while self.stack:
            try:
                # Получаем следующий элемент из текущего активного итератора
                current_item = next(self.stack[-1])
            except StopIteration:
                # Если текущий итератор закончился, убираем его из стека
                self.stack.pop()
                continue

            # Если элемент оказался списком, добавляем его итератор в стек
            if isinstance(current_item, list):
                self.stack.append(iter(current_item))
            else:
                return current_item

        raise StopIteration


def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == [
        'a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!'
    ]


if __name__ == '__main__':
    test_3()
