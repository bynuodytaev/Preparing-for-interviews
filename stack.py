class Stack:
    """Класс стека (LIFO)"""
    
    def __init__(self):
        self._items = []
    
    def is_empty(self):
        return len(self._items) == 0
    
    def push(self, item):
        self._items.append(item)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]
    
    def size(self):
        return len(self._items)


def is_balanced(brackets_string):
    """Проверяет, сбалансирована ли строка со скобками"""
    stack = Stack()
    
    # Словарь: закрывающая скобка → открывающая
    bracket_pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }
    
    opening_brackets = set(bracket_pairs.values())
    
    for char in brackets_string:
        if char in opening_brackets:
            stack.push(char)
        elif char in bracket_pairs:
            if stack.is_empty():
                return False
            top = stack.pop()
            if top != bracket_pairs[char]:
                return False
    
    return stack.is_empty()


if __name__ == "__main__":
    # ✅ ПРИНИМАЕМ ВВОД ОТ ПОЛЬЗОВАТЕЛЯ
    user_input = input("Введите строку со скобками: ")
    
    # Проверяем
    result = is_balanced(user_input)
    
    # ✅ ПРАВИЛЬНЫЙ ВЫВОД
    if result:
        print("Сбалансированно")
    else:
        print("Несбалансированно")