import logging

# Налаштування логування: запис помилок у файл errors.log
logging.basicConfig(
    filename='errors.log', 
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

class NegativeNumberError(Exception):
    """Користувацький виняток для обробки від'ємних чисел."""
    pass

def get_positive_integer():
    """
    Функція запитує у користувача ціле додатне число, 
    обробляє помилки вводу та логує їх у файл.
    """
    while True:
        user_input = input("Введіть ціле додатне число: ").strip()
        
        try:
            # Спроба перетворення введеного рядка в ціле число
            number = int(user_input)
            
            # Штучна генерація власного винятку, якщо число від'ємне
            if number < 0:
                raise NegativeNumberError("Введене число не може бути від'ємним!")
                
        except ValueError:
            # Перехоплення помилки, коли введено літери або дробове число
            error_msg = f"Некоректний ввід. Значення '{user_input}' не є цілим числом."
            print(f"[!] Помилка: {error_msg}")
            logging.error(error_msg) # Запис у логфайл
            
        except NegativeNumberError as e:
            # Перехоплення користувацького винятку
            print(f"[!] Помилка логіки: {e}")
            logging.error(f"Спроба введення від'ємного числа: {number}")
            
        else:
            # Виконується лише якщо помилок не виникло
            print(f"[*] Успіх! Ви ввели коректне число: {number}")
            return number
            
        finally:
            # Виконується завжди в кінці кожної ітерації
            print("--- Спроба введення завершена ---\n")

def main():
    print("=" * 55)
    print(" ПРОГРАМА ДЛЯ ПЕРЕВІРКИ КОРЕКТНОСТІ ВВОДУ ЦІЛИХ ЧИСЕЛ ")
    print("=" * 55)
    
    print("Увага: Всі помилки вводу автоматично фіксуються у файлі 'errors.log'\n")
    
    result = get_positive_integer()
    
    print("=" * 55)
    print(f"Роботу програми успішно завершено. Прийняте число: {result}")
    print("=" * 55)

if __name__ == "__main__":
    main()