#Mod_4_Total_salary
def calculate_salary_stats(file_path):
    total = 0
    count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                name, salary = line.split(",")
                salary = float(salary)
                total += salary
                count += 1

        if count == 0:
            return 0, 0
        average = total / count

    except FileNotFoundError:
        print("Файл не знайдено")
        return 0, 0

    except OSError:
        print("Помилка читання файлу")
        return 0, 0

    except ValueError:
        print("Неправильний формат даних у файлі")
        return 0, 0

    return total, average
total, average = calculate_salary_stats(r"C:\Python\test\Module_4\tabulegram.txt")

print(f"Загальна сума заробітної плати: {total}")
print(f"Середня заробітна плата: {average}")
#test