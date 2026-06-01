window.onload = function () {
    var btn = document.getElementById("cnopka");

    if (btn) {
        btn.onclick = function (event) {
            var login = document.getElementById("login").value;
            var password = document.getElementById("password").value;
            var passwordCheck = document.getElementById("password_check").value;

            // 1. Проверяем на пустые поля
            if (login === "" || password === "" || passwordCheck === "") {
                event.preventDefault();
                alert("Заполните все поля!");
            }
            // 2. Проверяем длину пароля
            else if (password.length < 8) {
                event.preventDefault();
                alert("Пароль должен иметь не менее 8-ми символов!");
            }
            // 3. Проверяем на простой пароль
            else if (password === "11111111") {
                event.preventDefault();
                alert("Пароль слишком лёгкий!");
            }
            // 4. Проверяем совпадение паролей
            else if (password !== passwordCheck) {
                event.preventDefault();
                alert("Пароли не совпадают!");
            }
            // Если всё отлично
            else {
                alert("Вы успешно зарегистрированы!");
            }
        };
    }
};