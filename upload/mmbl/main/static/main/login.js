window.onload = function () {
    var btn = document.getElementById("cnopka");

    if (btn) {
        btn.onclick = function (event) {
            event.preventDefault();

            var login = document.getElementById("login").value;
            var password = document.getElementById("password").value;

            // Достаем данные аккаунта, который только что зарегистрировали
            var savedUser = localStorage.getItem("custom_username");
            var savedPass = localStorage.getItem("custom_password");

            if (login === "" && password === "") {
                alert("Заполните поля!");
            }
            else if (login === "") {
                alert("Заполните поле Ник!");
            }
            else if (password === "") {
                alert("Заполните поле Пароль!");
            }

            else if
                (login === savedUser && password === savedPass) // Проверка нового аккаунта
            ) {
                alert("Вы авторизованы!");
                window.location.href = "/menu/";
            }
            else {
                alert("Неверный логин или пароль!");
            }
        }
    }
}