no_of_students = int(input("How many students on the course? "))
desired_group_size = int(input("Desired group size? "))
has_extra = (no_of_students % desired_group_size > 0)
print(f"Number of groups formed: {no_of_students // desired_group_size + has_extra}")