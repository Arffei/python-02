n = int(input("Сколько этапов введёшь? "))

stages = []
for i in range(n):
    stages.append(input(f"Этап {i + 1}: "))

print(*stages, sep="=>")