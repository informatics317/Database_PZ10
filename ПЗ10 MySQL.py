import mysql.connector

def user_verification(user_name, user, password):
    try:
        conn = mysql.connector.connect(
            host='localhost',
            port=3306,
            database='University',
            user=user,
            password=password)
        cursor = conn.cursor(buffered=True)
        print('Подключение успешно')
        print(f'Проверка пользователя: {user_name}')

        # Чтение представлений
        views = {
            'vw_student_grades': 'SELECT * FROM vw_student_grades;',
            'vw_student_groups': 'SELECT * FROM vw_student_groups;',
            'vw_subject_teachers': 'SELECT * FROM vw_subject_teachers;'}

        for view_name, query in views.items():
            try:
                cursor.execute(query)
                print(f'+ Чтение представления {view_name} - РАЗРЕШЕНО')
            except:
                print(f'- Чтение представления {view_name} - ЗАПРЕЩЕНО')

        # Вставка в таблицу grades
        try:
            cursor.execute(
                "INSERT INTO grades(grade_id, student_id, subject_id, grade_value, grade_date)"
                "VALUES (5, 3, 2, 2, '2026-07-16');")
            conn.commit()
            print('+ Вставка в таблицу grades - РАЗРЕШЕНО')
        except:
            conn.rollback()
            print(f'- Вставка в таблицу grades - ЗАПРЕЩЕНО')

        # Обновление в таблице grades
        try:
            cursor.execute(
                'UPDATE grades SET grade_value = 4 WHERE student_id = 2')
            conn.commit()
            print('+ Обновление таблицы grades - РАЗРЕШЕНО')
        except:
            conn.rollback()
            print(f'- Обновление таблицы grades - ЗАПРЕЩЕНО')

        # Вставка в таблицу groups
        try:
            cursor.execute(
                "INSERT INTO `University`.`groups`"
                "(`group_id`, `group_name`)"
                "VALUES (5, 'Группа 105');")
            conn.commit()
            print('+ Вставка в таблицу groups - РАЗРЕШЕНО')
        except:
            conn.rollback()
            print(f'- Вставка в таблицу groups - ЗАПРЕЩЕНО')

        # Чтение всех таблиц
        tables = ['grades', 'students', 'groups', 'teachers', 'subjects']
        for t in tables:
            try:
                cursor.execute(f'SELECT * FROM University.{t}')
                print(f'+ Чтение таблицы {t} - РАЗРЕШЕНО')
            except:
                print(f'- Чтение таблицы {t} - ЗАПРЕЩЕНО')

        cursor.close()
        conn.close()
    except:
        print(f'Ошибка подключения')


user_verification('Наблюдатель', 'observer_user', 'observer123')
# user_verification('Администратор', 'admin', 'admin')
# user_verification('Оператор', 'operator_user', 'operator123')