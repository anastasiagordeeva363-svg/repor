document.addEventListener("DOMContentLoaded", function () {
    // Находим форму (лучше по ID формы, но можно и по кнопке)
    var btn = document.getElementById("Cnopka") || document.getElementById("cnopka");
    
    if (btn) {
        // Находим родительскую форму, в которой лежит кнопка
        var form = btn.closest("form");

        if (form) {
            form.onsubmit = function (event) {
                var isValid = true;

                // 1. Проверяем базовые поля
                var mainFields = ["team_name", "link"];
                for (var i = 0; i < mainFields.length; i++) {
                    var el = document.getElementById(mainFields[i]);
                    if (!el || el.value.trim() === "") {
                        isValid = false;
                    }
                }

                // 2. Проверяем динамические поля (от 1 до 5) в цикле
                for (var j = 1; j <= 5; j++) {
                    var usernameEl = document.getElementById("username_mmbl_" + j);
                    var idEl = document.getElementById("id_mmbl_" + j);

                    if (!usernameEl || usernameEl.value.trim() === "" || !idEl || idEl.value.trim() === "") {
                        isValid = false;
                        break; // Если нашли хоть одно пустое поле, дальше можно не проверять
                    }
                }

                // 3. Логика отправки
                if (!isValid) {
                    event.preventDefault(); // Останавливаем отправку в Django
                    alert("Заполните все поля заявки!");
                } else {
                    alert("Заявка успешно отправлена на рассмотрение!");
                    // ВАЖНО: Никаких window.location.href здесь быть не должно!
                    // Django сам обработает POST-запрос и перенаправит куда нужно через redirect().
                }
            };
        }
    }
});