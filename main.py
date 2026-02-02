import datetime

max_attempt = 3
min_attempt = 0


while min_attempt < max_attempt:
    try:
        username = input("Enter the username: ")

        if username != "Admin":
            raise Exception("Invalid Username")

        password = input("Enter the password: ")

        if password != "Admin@1234":
            raise Exception("Invalid Password")

        print("Login Successful")

        try:
            with open("D:\\python programming\\Login System\\login_log.txt", "a") as f:
                f.write(
                    f"Login Successfull | Username: {username} | Time: {datetime.datetime.now()}\n"
                )
        except PermissionError:
            print("Unable to write Login logs")

        break

    except Exception as e:
        min_attempt += 1
        print(e)

        remaining = max_attempt - min_attempt
        print("Attempt Left: ", remaining)

        try:
            with open("D:\\python programming\\Login System\\login_log.txt", "a") as error_file:
                error_file.write(
                    f"Username: {username}| Error: {e} | Time: {datetime.datetime.now()}\n"
                )

        except PermissionError:
            print("unable to write lock log")

        if min_attempt == max_attempt:
            print("Account locked !!!!")

            try:
                with open("D:\\python programming\\Login System\\login_log.txt", "a") as file:
                    file.write(
                        f"Account locked After 3 Failed Attempt | Time: {datetime.datetime.now()}\n"
                    )
            except PermissionError:
                print("file permission Error")
