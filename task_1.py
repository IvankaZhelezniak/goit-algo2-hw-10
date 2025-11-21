# Програма для складання розкладу занять за допомогою жадібного алгоритму.
# Усередині алгоритму додала «живий» лог, щоб було видно, хто коли обирається й які предмети покриваються.


# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        # Ім'я викладача
        self.first_name = first_name
        # Прізвище викладача
        self.last_name = last_name
        # Вік викладача (використовується при виборі наймолодшого кандидата)
        self.age = age
        # Електронна пошта викладача
        self.email = email
        # Множина предметів, які викладач може викладати (вхідні дані)
        self.can_teach_subjects = set(can_teach_subjects)
        # Множина предметів, які йому фактично призначили в розкладі (заповнюється алгоритмом)
        self.assigned_subjects = set()

    def __repr__(self):
        # Допоміжне представлення об'єкта для зручного друку при налагодженні
        return (f"Teacher({self.first_name} {self.last_name}, {self.age}, "
                f"{self.email}, can_teach={self.can_teach_subjects}, "
                f"assigned={self.assigned_subjects})")


def create_schedule(subjects, teachers, verbose: bool = False):
    """
    Жадібний алгоритм покриття множини для складання розкладу.

    Ідея:
      - маємо множину предметів `subjects`, які треба покрити,
        і список викладачів `teachers`.
      - на кожному кроці:
          1) дивимось, які предмети ще НЕ покриті;
          2) вибираємо викладача, який покриває найбільше з цих предметів;
          3) якщо таких кілька — беремо наймолодшого за віком;
          4) призначаємо йому ці предмети і видаляємо їх з "непокритих".
      - якщо на якомусь кроці ніхто не може покрити жоден з решти предметів —
        повертаємо None (розклад побудувати неможливо).

        verbose=True — виводить покроковий лог роботи алгоритму.
    """
    # Копія множини предметів, які ще залишилось покрити
    remaining_subjects = set(subjects)

    # На випадок повторного виклику функції — очищаємо попередні призначення
    for t in teachers:
        t.assigned_subjects = set()

    # Сюди додаватимемо викладачів, яких реально використали в розкладі
    schedule = []

    step = 1  # лічильник кроків алгоритму

    # Основний цикл: працюємо, доки є хоч один непокритий предмет
    while remaining_subjects:
        if verbose:
            print(f"\n=== КРОК {step} ===")
            print(f"Непокриті предмети зараз: {remaining_subjects}")
        best_teacher = None      # найкращий викладач на потій ітерації
        best_covers = set()      # які предмети він покриває серед непокритих

        # Перебираємо всіх викладачів і шукаємо найкращого
        for teacher in teachers:
            # Предмети, які цей викладач може додатково покрити
            can_cover = teacher.can_teach_subjects & remaining_subjects

            if verbose:
                print(
                    f"  Кандидат: {teacher.first_name} {teacher.last_name} "
                    f"(вік {teacher.age}) може покрити: {can_cover or '{}'}"
                )

            # Якщо не покриває нічого нового — пропускаємо
            if not can_cover:
                continue

            # Критерій вибору:
            # 1) найбільша кількість нових предметів
            # 2) при рівності — наймолодший за віком
            if (
                best_teacher is None or
                len(can_cover) > len(best_covers) or
                (len(can_cover) == len(best_covers) and teacher.age < best_teacher.age)
            ):
                best_teacher = teacher
                best_covers = can_cover

        # Якщо нікого не обрали — тупик, розклад побудувати неможливо
        if best_teacher is None:
            if verbose:
                print("\nНІХТО з викладачів не може покрити решту предметів.")
            return None

        # Лог обраного викладача
        if verbose:
            print(
                f"\n-> Обрали викладача: {best_teacher.first_name} {best_teacher.last_name} "
                f"(вік {best_teacher.age})"
            )
            print(f"   Він/вона покриває предмети: {best_covers}")

        # Призначаємо предмети викладачу
        best_teacher.assigned_subjects |= best_covers
        # Видаляємо ці предмети з множини непокритих
        remaining_subjects -= best_covers

        # Додаємо викладача в розклад, якщо його там ще немає
        if best_teacher not in schedule:
            schedule.append(best_teacher)

        if verbose:
            print(f"   Залишилось непокритих предметів: {remaining_subjects or '{}'}")

        step += 1

    # Якщо дійшли сюди — всі предмети покриті
    if verbose:
        print("\n=== УСІ ПРЕДМЕТИ ПОКРИТО ===")
    return schedule


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Список викладачів
    teachers = [
        Teacher(
            first_name='Олександр',
            last_name='Іваненко',
            age=45,
            email='o.ivanenko@example.com',
            can_teach_subjects={'Математика', 'Фізика'}
        ),
        Teacher(
            first_name='Марія',
            last_name='Петренко',
            age=38,
            email='m.petrenko@example.com',
            can_teach_subjects={'Хімія'}
        ),
        Teacher(
            first_name='Сергій',
            last_name='Коваленко',
            age=50,
            email='s.kovalenko@example.com',
            can_teach_subjects={'Інформатика', 'Математика'}
        ),
        Teacher(
            first_name='Наталія',
            last_name='Шевченко',
            age=29,
            email='n.shevchenko@example.com',
            can_teach_subjects={'Біологія', 'Хімія'}
        ),
        Teacher(
            first_name='Дмитро',
            last_name='Бондаренко',
            age=35,
            email='d.bondarenko@example.com',
            can_teach_subjects={'Фізика', 'Інформатика'}
        ),
        Teacher(
            first_name='Олена',
            last_name='Гриценко',
            age=42,
            email='o.grytsenko@example.com',
            can_teach_subjects={'Біологія'}
        ),
    ]

    # Виклик з verbose=True, щоб бачити покроковий лог
    schedule = create_schedule(subjects, teachers, verbose=True)

    print("\n================ РЕЗУЛЬТАТ =================\n")
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
